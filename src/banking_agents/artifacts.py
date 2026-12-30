"""Local Office/HTML renderers. User strings never become formulas or hyperlinks."""

import html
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


def render_docx(result, data, template, title, path):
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
    return rows, formulas


def render_xlsx(result, data, path):
    rows, formulas = spreadsheet_plan(result, data)
    with xlsxwriter.Workbook(
        str(path), {"strings_to_formulas": False, "strings_to_urls": False}
    ) as book:
        head = book.add_format(
            {"bold": True, "bg_color": "#153C57", "font_color": "white", "text_wrap": True}
        )
        wrap = book.add_format({"text_wrap": True, "valign": "top"})
        num = book.add_format({"num_format": "0.00"})

        def sheet(name, headers):
            s = book.add_worksheet(name)
            s.write_row(0, 0, headers, head)
            s.freeze_panes(1, 0)
            s.set_column(0, len(headers) - 1, 32, wrap)
            s.set_landscape()
            s.fit_to_pages(1, 0)
            s.repeat_rows(0)
            s.set_header("&LBanking Agent Kit&R" + LABEL)
            s.set_footer("&LAccountable reviewer required&RPage &P")
            return s

        metrics = sheet("Metrics", ["Measure", "Value", "Unit", "Formula definition", "Evidence"])
        for i, m in enumerate(result.metrics, 1):
            metrics.write_string(i, 0, m.name)
            if m.name in formulas:
                cached = float(m.value) if m.value is not None else "UNAVAILABLE"
                metrics.write_formula(i, 1, formulas[m.name], num, cached)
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


def render_pptx(result, data, template, title, path):
    prs = Presentation()
    prs.slide_width, prs.slide_height = SlideInches(13.333), SlideInches(7.5)
    chunks = [
        (
            "Draft overview",
            [
                result.subject,
                f"As of {data['as_of']} | {data['currency']} | {data['unit']}",
                "Accountable reviewer required; no approval or external action.",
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

            def box(x, y, w, h, text, size, color, bold=False, *, target_slide=slide):
                tf = target_slide.shapes.add_textbox(
                    SlideInches(x), SlideInches(y), SlideInches(w), SlideInches(h)
                ).text_frame
                tf.word_wrap = True
                for i, line in enumerate(text.split("\n")):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.text = line
                    p.font.size = SlidePt(size)
                    p.font.bold = bold
                    p.font.color.rgb = RGBColor.from_string(color)
                    p.space_after = SlidePt(8)

            box(0.5, 0.2, 12.3, 0.4, LABEL, 12, "557080", True)
            box(0.5, 0.8, 12.3, 0.8, heading, 30, "153C57", True)
            box(0.6, 1.8, 12.1, 4.8, "\n".join(lines[start : start + 8]), 18, "253747")
            box(
                0.5,
                7.0,
                12.3,
                0.3,
                f"Banking Agent Kit | Workflow {result.workflow_id} | {len(prs.slides)}",
                10,
                "557080",
            )
            slide.notes_slide.notes_text_frame.text = (
                title + "\n" + "\n".join(lines[start : start + 8])
            )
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


def render_html(result, data, template, title, path):
    esc = html.escape
    body = [
        f"<h1>{esc(title)}</h1><p>{LABEL}</p><p>{esc(result.subject)} • {esc(data['as_of'])}</p>"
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
        + "".join(body)
        + "</html>"
    )


RENDERERS = {"docx": render_docx, "pptx": render_pptx, "html": render_html}


def render_outputs(result, data, template, title, formats, directory):
    for fmt in formats:
        if fmt == "json":
            continue
        path = directory / f"draft.{fmt}"
        if fmt == "xlsx":
            render_xlsx(result, data, path)
        else:
            RENDERERS[fmt](result, data, template, title, path)
