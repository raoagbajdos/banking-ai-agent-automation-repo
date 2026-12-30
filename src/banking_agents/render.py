"""Editable artifacts with visible source links; never evaluate untrusted content."""

from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt

from .branding import apply_docx_brand
from .contracts import Result


def render_credit_memo(result: Result, data: dict, template: str, path: Path, brand=None):
    doc = Document()
    section = doc.sections[0]
    section.top_margin = section.bottom_margin = Inches(0.7)
    section.left_margin = section.right_margin = Inches(0.7)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(6)
    section.header.paragraphs[0].text = "BANKING AGENT KIT  /  SYNTHETIC • DRAFT • DETERMINISTIC"
    section.footer.paragraphs[
        0
    ].text = "For accountable human review. No lending decision or external action."
    doc.add_heading("Draft credit memorandum", 0)
    doc.add_paragraph(result.subject, "Subtitle")
    doc.add_paragraph(
        f"{data['period']} | {data['currency']} | {data['unit']} | industrial-corporate"
    )
    headings = [line[3:] for line in template.splitlines() if line.startswith("## ")]
    for index, heading in enumerate(headings):
        doc.add_heading(heading, 1)
        if index == 0:
            doc.add_paragraph(
                "Review the six supplied reported financial facts and one fictional term definition. All source references resolve in the evidence register. This deterministic draft is not a credit recommendation."
            )
        elif index == 1:
            doc.add_paragraph(
                f"Borrower identifier supplied in input: {result.subject}. Business outlook, ownership, facility request and repayment capacity remain unassessed."
            )
        elif index == 2:
            table = doc.add_table(rows=1, cols=3)
            table.style = "Light Shading Accent 1"
            for cell, text in zip(
                table.rows[0].cells,
                ["Reported measure", f"Amount ({data['currency']}, ones)", "Evidence"],
                strict=True,
            ):
                cell.text = text
            for name, fact in data["facts"].items():
                for cell, text in zip(
                    table.add_row().cells,
                    [name.replace("_", " "), fact["amount"], fact["source_id"]],
                    strict=True,
                ):
                    cell.text = text
        elif index == 3:
            for m in result.metrics:
                p = doc.add_paragraph()
                p.add_run(m.name.replace("_", " ").title() + ": ").bold = True
                p.add_run(f"{m.value or 'UNAVAILABLE'} {m.unit} [{', '.join(m.source_ids)}]")
                doc.add_paragraph(f"Formula: {m.formula}." + (f" {m.reason}." if m.reason else ""))
            doc.add_paragraph(
                f"Supplied fictional maximum: {data['definitions']['max_net_leverage']}x [{data['definitions']['source_id']}]."
            )
            for check in result.checks:
                doc.add_paragraph(f"{check.name}: {check.detail} [{', '.join(check.source_ids)}]")
        elif index == 4:
            doc.add_paragraph(
                "Repayment capacity, rating and overall covenant compliance are unavailable from this limited fact set. Passing a supplied ratio does not establish a lending conclusion. No projections or policy thresholds have been inferred."
            )
        elif index == 5:
            for limitation in result.limitations:
                doc.add_paragraph(limitation, "List Bullet")
        elif index == 6:
            doc.add_paragraph(
                "Reviewer: pending. Confirm identity and period; source versions and extraction; supplied definitions; arithmetic; supported narrative; missing information. Record reviewer decisions separately in the run record."
            )
        elif index == 7:
            for e in result.evidence:
                doc.add_paragraph(
                    f"[{e.source_id}] {e.document} • {e.version} • {e.locator} • {e.kind}"
                )
    doc.core_properties.title = "Synthetic draft credit memorandum"
    doc.core_properties.author = "Banking Agent Kit"
    apply_docx_brand(doc, brand)
    doc.save(path)


def inspect_docx(path: Path):
    doc = Document(path)
    text = "\n".join(p.text for p in doc.paragraphs)
    assert "Draft" in text and "Evidence" in text
    assert len(doc.tables) >= 1
    return {
        "paragraphs": len(doc.paragraphs),
        "tables": len(doc.tables),
        "visual_review": "pending",
    }
