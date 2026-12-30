"""Local Office/HTML renderers. User strings never become formulas or hyperlinks."""

import html
import re
import textwrap
from collections import defaultdict
from decimal import Decimal

import xlsxwriter
from docx import Document
from docx.shared import Inches, Pt
from openpyxl import load_workbook
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches as SlideInches
from pptx.util import Pt as SlidePt

from .branding import apply_docx_brand, brand_footer, brand_html_header, css_brand, load_brand
from .common import WorkflowError

LABEL = "SYNTHETIC • DRAFT • DETERMINISTIC"


def sections(result, template):
    """Use the explicitly loaded template's section order; reject omitted entry groups."""
    headings = [line[3:] for line in template.splitlines() if line.startswith("## ")]
    groups = defaultdict(list)
    for entry in result.entries:
        groups[entry.category].append(
            f"{entry.item}: {entry.detail} [{', '.join(entry.source_ids)}]"
        )
    if set(groups) - set(headings):
        raise WorkflowError("Template omits a populated workflow section")
    return [(heading, groups[heading]) for heading in headings]


def render_docx(result, data, template, title, path, brand=None):
    doc = Document()
    section = doc.sections[0]
    section.left_margin = section.right_margin = Inches(0.7)
    section.header.paragraphs[0].text = "BANKING AGENT KIT / " + LABEL
    section.footer.paragraphs[
        0
    ].text = "Accountable reviewer required. No external action or binding decision."
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10)
    doc.add_heading(title, 0)
    doc.add_paragraph(result.subject, "Subtitle")
    doc.add_paragraph(f"As of {data['as_of']} • {data['currency']} • {data['unit']}")
    doc.add_paragraph(
        f"Prepared by: {data.get('prepared_by', 'not supplied')} | Reviewer: {data.get('reviewer', 'pending')} | Reference: {data.get('reference_number', 'not supplied')}"
    )
    for heading, lines in sections(result, template):
        doc.add_heading(heading, 1)
        for line in lines or ["No items in this section for the supplied fixture."]:
            doc.add_paragraph(line, "List Bullet")
    doc.add_heading("Computed values", 1)
    table = doc.add_table(rows=1, cols=3)
    table.style = "Light Shading Accent 1"
    table.autofit = False
    for c, t in zip(
        table.rows[0].cells, ["Measure", "Value / unit", "Definition and lineage"], strict=True
    ):
        c.text = t
    for metric in result.metrics:
        for c, t in zip(
            table.add_row().cells,
            [
                metric.name.replace("_", " "),
                f"{metric.value or 'UNAVAILABLE'} {metric.unit}",
                f"{metric.formula} [{', '.join(metric.source_ids)}]",
            ],
            strict=True,
        ):
            c.text = t
    for row in table.rows:
        for cell, width in zip(row.cells, [1.7, 1.2, 4.0], strict=True):
            cell.width = Inches(width)
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(9)
    for heading, values in [
        (
            "Checks",
            [
                f"{c.name} ({c.status}): {c.detail} [{', '.join(c.source_ids)}]"
                for c in result.checks
            ],
        ),
        ("Limitations and review", result.limitations),
        (
            "Evidence register",
            [f"[{e.source_id}] {e.document} • {e.version} • {e.locator}" for e in result.evidence],
        ),
    ]:
        doc.add_heading(heading, 1)
        for value in values:
            doc.add_paragraph(value, "List Bullet")
    doc.add_paragraph(
        "Reviewer: pending. Validate source identity, definitions, computations and outstanding issues before use."
    )
    apply_docx_brand(doc, brand)
    doc.save(path)
    reopened = Document(path)
    if not reopened.tables:
        raise WorkflowError("Generated DOCX has no editable result table")


def spreadsheet_plan(result, data):
    """Return trusted input rows and Excel formulas owned by code, with Decimal caches."""
    rows, refs = [], {}

    def add(key, value, group, locator):
        rows.append((key, value, group, locator))
        ref = f"Inputs!B{len(rows) + 1}"
        refs[key] = ref
        return ref

    formulas = {}
    workflow_id = result.workflow_id
    if workflow_id == "031":
        for i, line in enumerate(data["lines"]):
            add(line["id"], line["amount"], data["mapping"][line["account"]], f"/lines/{i}")
        end = len(rows) + 1
        for metric in result.metrics:
            if metric.name in {"assets", "liabilities", "equity", "revenue", "expenses"}:
                formulas[metric.name] = f'=SUMIF(Inputs!C2:C{end},"{metric.name}",Inputs!B2:B{end})'
        formulas["balance_difference"] = "=B2-B3-B4"
        formulas["reported_profit"] = "=B5-B6"
    elif workflow_id == "033":
        for key in ("drawn_debt", "unrestricted_cash", "reported_ebitda"):
            add(key, data[key], "reported", "/" + key)
        for key in ("cash_cap", "max_ratio"):
            add(key, data["definition"][key], "supplied definition", "/definition/" + key)
        adjustment_refs = [
            add(f"adjustment_{i}", a["amount"], a["name"], f"/adjustments/{i}")
            for i, a in enumerate(data["adjustments"])
        ]
        adjustments = "+".join(adjustment_refs) or "0"
        formulas = {
            "permitted_cash": f"=MIN({refs['unrestricted_cash']},{refs['cash_cap']})",
            "covenant_ebitda": f"={refs['reported_ebitda']}+{adjustments}",
            "covenant_net_leverage": f'=IF(B3>0,({refs["drawn_debt"]}-B2)/B3,"UNAVAILABLE")',
            "covenant_headroom": f'=IF(ISNUMBER(B4),{refs["max_ratio"]}-B4,"UNAVAILABLE")',
        }
    elif workflow_id == "022":
        for period in ("prior", "current"):
            for name in ("revenue", "approved_exposure", "service_incidents"):
                add(f"{period}_{name}", data[period][name], period, f"/{period}/{name}")
        p, c = refs["prior_revenue"], refs["current_revenue"]
        formulas = {
            "revenue_change": f"={c}-{p}",
            "revenue_growth_percent": f'=IF({p}>0,({c}-{p})/{p}*100,"UNAVAILABLE")',
            "exposure_change": f"={refs['current_approved_exposure']}-{refs['prior_approved_exposure']}",
            "incident_change": f"={refs['current_service_incidents']}-{refs['prior_service_incidents']}",
        }
    elif workflow_id == "001":
        for side in ("bank", "ledger"):
            for i, item in enumerate(data[side]):
                add(side + str(i), item["amount"], side, f"/{side}/{i}")
        end = len(rows) + 1
        formulas["signed_balance_difference"] = (
            f'=SUMIF(Inputs!C2:C{end},"bank",Inputs!B2:B{end})-SUMIF(Inputs!C2:C{end},"ledger",Inputs!B2:B{end})'
        )
    elif workflow_id == "027":
        for i, client in enumerate(data["clients"]):
            add(f"exposure_{i}", client["exposure"], "exposure", f"/clients/{i}/exposure")
            add(f"incidents_{i}", client["incidents"], "incidents", f"/clients/{i}/incidents")
        end = len(rows) + 1
        formulas = {
            "total_exposure": f'=SUMIF(Inputs!C2:C{end},"exposure",Inputs!B2:B{end})',
            "service_incidents": f'=SUMIF(Inputs!C2:C{end},"incidents",Inputs!B2:B{end})',
        }
    elif workflow_id == "101":
        for i, component in enumerate(data["components"]):
            add(component["id"], component["amount"], component["category"], f"/components/{i}")
        end = len(rows) + 1
        reported = add("reported_pnl", data["reported_pnl"], "reported", "/reported_pnl")
        formulas = {
            "reported_pnl": f"={reported}",
            "component_sum": f"=SUM(Inputs!B2:B{end})",
            "fees": f'=SUMIF(Inputs!C2:C{end},"fees",Inputs!B2:B{end})',
            "unexplained_residual": "=B2-B3",
        }
    elif result.tables:

        def flatten(node, pointer=""):
            if isinstance(node, dict):
                for key, value in node.items():
                    flatten(value, pointer + "/" + key)
            elif isinstance(node, list):
                for i, value in enumerate(node):
                    flatten(value, pointer + "/" + str(i))
            elif isinstance(node, str) and re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", node):
                add(pointer, node, "supplied", pointer)

        flatten(data)
    return rows, formulas


def render_xlsx(result, data, path, brand=None, template_mode=False):
    brand = brand or load_brand()
    rows, formulas = spreadsheet_plan(result, data)
    with xlsxwriter.Workbook(
        str(path), {"strings_to_formulas": False, "strings_to_urls": False}
    ) as book:
        head = book.add_format(
            {
                "bold": True,
                "bg_color": brand["colours"]["primary"],
                "font_color": "white",
                "text_wrap": True,
                "font_name": brand.get("_font", brand["font_family"]),
            }
        )
        wrap = book.add_format(
            {
                "text_wrap": True,
                "valign": "top",
                "font_name": brand.get("_font", brand["font_family"]),
                "font_color": brand["colours"]["text"],
            }
        )
        num = book.add_format(
            {
                "num_format": "#,##0.00;[Red](#,##0.00)",
                "font_name": brand.get("_font", brand["font_family"]),
            }
        )
        book.set_properties(
            {"author": brand["display_name"], "title": result.subject + " — " + LABEL}
        )

        def sheet(name, headers):
            s = book.add_worksheet(name)
            s.write_row(0, 0, headers, head)
            s.freeze_panes(1, 0)
            s.set_column(0, len(headers) - 1, 32, wrap)
            s.set_landscape()
            s.fit_to_pages(1, 0)
            s.repeat_rows(0)
            s.set_header("&L" + brand["short_name"].replace("&", "&&") + "&R" + LABEL)
            s.set_footer("&L" + brand["footer"].replace("&", "&&") + "&RPage &P")
            s.set_row(0, 36)
            return s

        metrics = sheet("Metrics", ["Measure", "Value", "Unit", "Formula definition", "Evidence"])
        for i, m in enumerate(result.metrics, 1):
            metrics.write_string(i, 0, m.name)
            if m.name in formulas:
                cached = float(m.value) if m.value is not None else "UNAVAILABLE"
                formula = formulas[m.name]
                if template_mode:
                    formula = f'=IF(COUNT(Inputs!B2:B{len(rows) + 1})={len(rows)},{formula[1:]},"UNAVAILABLE")'
                metrics.write_formula(i, 1, formula, num, cached)
            elif m.value is not None:
                metrics.write_number(i, 1, float(m.value), num)
            else:
                metrics.write_string(i, 1, "UNAVAILABLE")
            metrics.write_row(i, 2, [m.unit, m.formula, ", ".join(m.source_ids)])
        inputs = sheet(
            "Inputs", ["Input", "Value (currency ones or count)", "Category", "JSON pointer"]
        )
        for i, (key, value, group, pointer) in enumerate(rows, 1):
            inputs.write_string(i, 0, key)
            if template_mode or value is None:
                inputs.write_blank(i, 1, None, num)
            else:
                inputs.write_number(i, 1, float(value), num)
            inputs.write_string(i, 2, group)
            inputs.write_string(i, 3, pointer)
        register = sheet("Register", ["Section", "Item", "Detail", "Evidence"])
        for i, e in enumerate(result.entries, 1):
            register.write_row(i, 0, [e.category, e.item, e.detail, ", ".join(e.source_ids)])
            register.set_row(i, 60)
        evidence = sheet("Evidence", ["Source ID", "Document", "Version", "Locator", "SHA256"])
        for i, e in enumerate(result.evidence, 1):
            evidence.write_row(i, 0, [e.source_id, e.document, e.version, e.locator, e.sha256])
        checks = sheet("Checks", ["Check", "Status", "Detail", "Evidence"])
        for i, c in enumerate(result.checks, 1):
            checks.write_row(i, 0, [c.name, c.status, c.detail, ", ".join(c.source_ids)])
        notes = sheet("Read me", ["Status / assumptions", "Detail"])
        notes.write_row(1, 0, [LABEL, result.subject])
        notes.write_row(
            2, 0, ["Context", f"{data['currency']}, {data['unit']}; as of {data['as_of']}"]
        )
        notes.write_row(
            3,
            0,
            [
                "Recalculation",
                "Formula caches contain checked Python results for the fixture. Open in Excel/LibreOffice and recalculate after edits. External recalculation is unverified.",
            ],
        )
        notes.set_column(1, 1, 95, wrap)
        for i, text in enumerate(result.limitations, 4):
            notes.write_row(i, 0, ["Limitation", text])
            notes.set_row(i, 45)
        notes.write_row(len(result.limitations) + 5, 0, ["Organisation", brand["display_name"]])
        notes.write_row(
            len(result.limitations) + 6,
            0,
            [
                "Report / reviewer",
                f"{data.get('reference_number', 'not supplied')} / {data.get('reviewer', 'pending')}",
            ],
        )
        notes.write_row(
            len(result.limitations) + 7,
            0,
            [
                "Customisation",
                "Downloaded native templates are editable working documents. Python and section definitions control future runs; editing a native copy does not change the renderer.",
            ],
        )
        if brand.get("_logo_path"):
            notes.insert_image("D2", brand["_logo_path"], {"x_scale": 0.5, "y_scale": 0.5})
        calculations = sheet(
            "Calculations",
            ["Metric", "Formula / definition", "Displayed result", "Source references"],
        )
        for i, m in enumerate(result.metrics, 1):
            calculations.write_row(
                i,
                0,
                [
                    m.name,
                    m.formula,
                    m.value if m.value is not None else "UNAVAILABLE",
                    ", ".join(m.source_ids),
                ],
            )
        for schedule in result.tables:
            if len(schedule.name) > 31 or re.search(r"[\[\]:*?/\\]", schedule.name):
                raise WorkflowError("Unsafe schedule name")
            s = sheet(schedule.name, schedule.columns + ["Evidence"])
            for i, row in enumerate(schedule.rows, 1):
                for j, value in enumerate(row.values):
                    if str(j) in row.formulas:
                        formula = row.formulas[str(j)]
                        if template_mode and not formula.startswith("=IF("):
                            refs = sorted(set(re.findall(r"\b[A-Z]+[0-9]+\b", formula)))
                            if refs:
                                formula = f'=IF(COUNT({",".join(refs)})={len(refs)},{formula[1:]},"UNAVAILABLE")'
                        if (
                            not formula.startswith("=")
                            or "[" in formula
                            or "HYPERLINK" in formula.upper()
                        ):
                            raise WorkflowError("Unsafe generated formula")
                        s.write_formula(
                            i, j, formula, num, float(value) if value is not None else "UNAVAILABLE"
                        )
                    elif j in schedule.numeric_columns:
                        if value is None:
                            s.write_blank(i, j, None, num)
                        else:
                            s.write_number(i, j, float(value), num)
                    else:
                        s.write_string(i, j, value if value is not None else "UNAVAILABLE")
                s.write_string(i, len(schedule.columns), ", ".join(row.source_ids))
                s.set_row(i, 45)
            s.autofilter(0, 0, max(1, len(schedule.rows)), len(schedule.columns) - 1)
        for worksheet in book.worksheets():
            worksheet.print_area(0, 0, max(worksheet.dim_rowmax or 0, 1), worksheet.dim_colmax or 1)
        if rows:
            inputs.data_validation(
                1,
                1,
                len(rows),
                1,
                {
                    "validate": "decimal",
                    "criteria": "between",
                    "minimum": -9999999999999,
                    "maximum": 9999999999999,
                    "input_title": "Supplied value",
                    "input_message": "Keep units, date, sign and evidence; blank is unavailable.",
                },
            )
    inspect_xlsx(path, result)


def inspect_xlsx(path, result):
    cached = load_workbook(path, data_only=True)
    for sheet in cached:
        for row in sheet:
            if any(c.data_type == "e" for c in row):
                raise WorkflowError("Workbook contains an Excel error cell")
    for i, metric in enumerate(result.metrics, 2):
        actual = cached["Metrics"].cell(i, 2).value
        if metric.value is None:
            if actual != "UNAVAILABLE":
                raise WorkflowError("Missing ratio displayed as a numeric workbook value")
        elif abs(Decimal(str(actual)) - Decimal(metric.value)) > Decimal("0.005"):
            raise WorkflowError("Workbook cached value disagrees with Decimal result")
    cached.close()


def render_pptx(result, data, template, title, path, brand=None, template_mode=False):
    brand = brand or load_brand()
    prs = Presentation()
    prs.slide_width, prs.slide_height = SlideInches(13.333), SlideInches(7.5)
    chunks = [
        (
            "Draft overview",
            [
                result.subject,
                brand["display_name"],
                f"As of {data['as_of']} | {data['currency']} | {data['unit']}",
                "Accountable reviewer required; no approval or external action.",
                f"Prepared by {data.get('prepared_by', 'not supplied')}; reviewer {data.get('reviewer', 'pending')}; ref {data.get('reference_number', 'not supplied')}",
            ],
        )
    ]
    chunks += sections(result, template)
    chunks += [
        (
            "Computed values",
            [
                f"{m.name}: {m.value or 'UNAVAILABLE'} {m.unit} [{', '.join(m.source_ids)}]"
                for m in result.metrics
            ],
        ),
        ("Limitations and review", result.limitations),
        (
            "Evidence",
            [f"[{e.source_id}] {e.document}: {e.locator} ({e.version})" for e in result.evidence],
        ),
    ]
    for heading, items in chunks:
        lines = [line for item in items for line in textwrap.wrap(item, width=88)] or [
            "No items for this fixture."
        ]
        for start in range(0, len(lines), 8):
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            slide.background.fill.solid()
            slide.background.fill.fore_color.rgb = RGBColor.from_string(
                brand["colours"]["background"][1:]
            )

            def box(x, y, w, h, text, size, color, bold=False, *, target_slide=slide):
                tf = target_slide.shapes.add_textbox(
                    SlideInches(x), SlideInches(y), SlideInches(w), SlideInches(h)
                ).text_frame
                tf.word_wrap = True
                for i, line in enumerate(text.split("\n")):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.text = line
                    p.font.size = SlidePt(size)
                    p.font.name = brand.get("_font", brand["font_family"])
                    p.font.bold = bold
                    p.font.color.rgb = RGBColor.from_string(color)
                    p.space_after = SlidePt(8)

            box(
                0.5,
                0.2,
                11.4,
                0.4,
                brand["short_name"] + " / " + LABEL,
                11,
                brand["colours"]["accent"][1:],
                True,
            )
            box(0.5, 0.8, 12.3, 0.8, heading, 30, brand["colours"]["primary"][1:], True)
            box(
                0.6,
                1.8,
                12.1,
                4.8,
                "\n".join(lines[start : start + 8]),
                18,
                brand["colours"]["text"][1:],
            )
            if brand.get("_logo_path"):
                slide.shapes.add_picture(
                    brand["_logo_path"], SlideInches(12), SlideInches(0.15), width=SlideInches(0.8)
                )
            box(
                0.5,
                7.0,
                12.3,
                0.3,
                f"{brand['short_name']} | Workflow {result.workflow_id} | {len(prs.slides)} | {brand['footer'][:80]}",
                10,
                "557080",
            )
            slide.notes_slide.notes_text_frame.text = (
                title + "\n" + "\n".join(lines[start : start + 8])
            )
    # Native editable summary table and chart, with source/definition notes.
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "Validated figures — " + data["currency"] + " (not additive)"
    selected = [m for m in result.metrics if m.value is not None and m.unit == data["currency"]][:4]
    t = slide.shapes.add_table(
        min(len(result.metrics), 6) + 1,
        3,
        SlideInches(0.5),
        SlideInches(1.7),
        SlideInches(6),
        SlideInches(3.8),
    ).table
    for cell, label in zip(t.rows[0].cells, ["Measure", "Value", "Unit"], strict=True):
        cell.text = label
    for row, m in zip(list(t.rows)[1:], result.metrics[:6], strict=True):
        for cell, value in zip(row.cells, [m.name, m.value or "UNAVAILABLE", m.unit], strict=True):
            cell.text = value
    if selected:
        from pptx.chart.data import CategoryChartData
        from pptx.enum.chart import XL_CHART_TYPE

        chart = CategoryChartData()
        chart.categories = [m.name.replace("_", " ") for m in selected]
        chart.add_series(data["currency"], [float(m.value) for m in selected])
        slide.shapes.add_chart(
            XL_CHART_TYPE.COLUMN_CLUSTERED,
            SlideInches(7),
            SlideInches(1.7),
            SlideInches(5.7),
            SlideInches(4.4),
            chart,
        )
    slide.notes_slide.notes_text_frame.text = (
        LABEL
        + "\n"
        + "\n".join(f"{m.name}: {m.formula}; sources {m.source_ids}" for m in result.metrics[:6])
    )
    if template_mode and not selected and result.metrics:
        from pptx.chart.data import CategoryChartData
        from pptx.enum.chart import XL_CHART_TYPE

        chart = CategoryChartData()
        chart.categories = [m.name for m in result.metrics[:4]]
        chart.add_series("Complete validated input data", [None] * len(chart.categories))
        slide.shapes.add_chart(
            XL_CHART_TYPE.COLUMN_CLUSTERED,
            SlideInches(7),
            SlideInches(1.7),
            SlideInches(5.7),
            SlideInches(4.4),
            chart,
        )
    summary = prs.slides[-1]
    tf = summary.shapes.add_textbox(
        SlideInches(0.5), SlideInches(0.15), SlideInches(11), SlideInches(0.35)
    ).text_frame
    tf.text = brand["short_name"] + " / " + LABEL
    tf.paragraphs[0].font.size = SlidePt(10)
    tf = summary.shapes.add_textbox(
        SlideInches(0.5), SlideInches(7), SlideInches(12), SlideInches(0.3)
    ).text_frame
    tf.text = brand["footer"][:100] + " | Banking Agent Kit"
    tf.paragraphs[0].font.size = SlidePt(9)
    if brand.get("_logo_path"):
        summary.shapes.add_picture(
            brand["_logo_path"], SlideInches(12), SlideInches(0.15), width=SlideInches(0.8)
        )
    for slide in prs.slides:
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = RGBColor.from_string(
            brand["colours"]["background"][1:]
        )
        for shape in slide.shapes:
            if shape.has_table:
                for ri, row in enumerate(shape.table.rows):
                    for cell in row.cells:
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = RGBColor.from_string(
                            brand["colours"]["primary" if ri == 0 else "background"][1:]
                        )
                        for p in cell.text_frame.paragraphs:
                            p.font.size = SlidePt(12)
                            p.font.name = brand.get("_font", brand["font_family"])
                            p.font.color.rgb = RGBColor.from_string(
                                "FFFFFF" if ri == 0 else brand["colours"]["text"][1:]
                            )
            if shape.has_chart:
                for series in shape.chart.series:
                    series.format.fill.solid()
                    series.format.fill.fore_color.rgb = RGBColor.from_string(
                        brand["colours"]["accent"][1:]
                    )
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    p.font.name = brand.get("_font", brand["font_family"])
                    if shape == slide.shapes.title:
                        p.font.color.rgb = RGBColor.from_string(brand["colours"]["primary"][1:])
    prs.core_properties.author = brand["display_name"]
    prs.save(path)
    reopened = Presentation(path)
    for slide in reopened.slides:
        for shape in slide.shapes:
            if (
                shape.left < 0
                or shape.top < 0
                or shape.left + shape.width > prs.slide_width
                or shape.top + shape.height > prs.slide_height
            ):
                raise WorkflowError("Slide shape exceeds slide bounds")


def render_html(result, data, template, title, path, brand=None):
    brand = brand or load_brand()
    esc = html.escape
    body = [
        brand_html_header(brand),
        f"<h1>{esc(title)}</h1><p>{LABEL}</p><p>{esc(result.subject)} • {esc(data['as_of'])}</p>",
    ]
    for heading, lines in sections(result, template):
        body.append(
            f"<h2>{esc(heading)}</h2><ul>"
            + "".join(f"<li>{esc(line)}</li>" for line in lines)
            + "</ul>"
        )
    body.append(
        "<h2>Limitations and review</h2><ul>"
        + "".join(f"<li>{esc(t)}</li>" for t in result.limitations)
        + "</ul>"
    )
    body.append(
        "<h2>Evidence</h2><ul>"
        + "".join(
            f"<li>{esc(e.source_id)}: {esc(e.document)} {esc(e.locator)} ({esc(e.version)})</li>"
            for e in result.evidence
        )
        + "</ul>"
    )
    path.write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'
        + esc(title)
        + "</title><style>body{max-width:65em;margin:3em auto;font:18px/1.6 system-ui;padding:1em;color:#153c57}li{margin:.6em 0}</style>"
        + "<style>"
        + css_brand(brand)
        + "</style>"
        + "".join(body)
        + "<footer>"
        + esc(brand_footer(brand))
        + "</footer>"
        + "</html>"
    )


RENDERERS = {"docx": render_docx, "pptx": render_pptx, "html": render_html}


def render_outputs(result, data, template, title, formats, directory, brand=None):
    for fmt in formats:
        if fmt == "json":
            continue
        path = directory / f"draft.{fmt}"
        if fmt == "xlsx":
            render_xlsx(result, data, path, brand=brand)
        else:
            RENDERERS[fmt](result, data, template, title, path, brand=brand)
