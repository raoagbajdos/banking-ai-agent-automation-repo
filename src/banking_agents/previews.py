"""Honest HTML views of actual native files. These are not Office page/slide renderings."""

import base64
import html
from importlib.metadata import version
from pathlib import Path

from docx import Document
from openpyxl import load_workbook
from pptx import Presentation

from .branding import brand_footer, css_brand, load_brand
from .common import digest, write_json

STYLE = """*{box-sizing:border-box}body{font:16px/1.5 Arial,sans-serif;margin:0;padding:30px;color:#253747;background:#f5f7f9}main{max-width:1250px;margin:auto}.banner{padding:14px 20px;background:white;border-left:5px solid #187584;margin-bottom:20px}h1{font-size:30px;line-height:1.2}h2{font-size:22px}table{width:100%;table-layout:fixed;border-collapse:collapse;background:white;margin:18px 0}td,th{border-bottom:1px solid #d3dce2;text-align:left;padding:10px;overflow-wrap:anywhere;font-size:15px;vertical-align:top}th{background:#153c57;color:white}.slide{position:relative;width:1150px;height:647px;max-width:100%;background:white;border:1px solid #bdcbd4;overflow:hidden}.shape{position:absolute;overflow:hidden;white-space:pre-wrap;line-height:1.25;overflow-wrap:anywhere}.shape p{margin:0 0 6px}.shape table{margin:0}.shape td,.shape th{font-size:12px;padding:5px}footer{margin-top:20px;font-size:14px}.native-label{font-weight:bold}svg text{font:12px Arial} @media(max-width:700px){body{padding:15px}h1{font-size:25px}.slide{height:400px}}"""


def table_html(rows):
    rows = list(rows)
    if not rows:
        return "<p>No records</p>"
    out = ["<table>"]
    for i, row in enumerate(rows):
        tag = "th" if i == 0 else "td"
        out.append(
            "<tr>"
            + "".join(
                "<"
                + tag
                + ">"
                + html.escape("UNAVAILABLE" if value is None else str(value))
                + "</"
                + tag
                + ">"
                for value in row
            )
            + "</tr>"
        )
    return "".join(out) + "</table>"


def artifact_preview(native: Path, destination: Path, brand_path=None, slide_number=None):
    brand = load_brand(brand_path)
    if brand_path is None:
        # The caller supplies a profile for custom runs; default is the public project identity.
        brand = load_brand()
    esc = html.escape
    body = []
    tool = "native file parser → explicitly labelled HTML preview"
    if native.suffix == ".xlsx":
        book = load_workbook(native, data_only=True)
        body.append(
            "<h2>Checked displayed metrics</h2>"
            + table_html([[c.value for c in row[:3]] for row in list(book["Metrics"].rows)[:13]])
        )
        for name in book.sheetnames:
            if name in [
                "Metrics",
                "Inputs",
                "Calculations",
                "Register",
                "Read me",
                "Checks",
                "Evidence",
            ]:
                continue
            values = [[c.value for c in row] for row in list(book[name].rows)[:12]]
            if values:
                body.append("<h2>" + esc(name) + " — selected columns, original values</h2>")
                # Split wide schedules rather than shrink them into unreadable screenshots.
                for start in range(0, min(len(values[0]), 12), 6):
                    body.append(table_html([row[start : start + 6] for row in values]))
        book.close()
    elif native.suffix == ".pptx":
        prs = Presentation(native)
        index = slide_number if slide_number is not None else len(prs.slides) - 1
        slide = prs.slides[index]
        body.append(
            "<p>Source slide "
            + str(index + 1)
            + '; text/table/chart content from the native PPTX. Layout is an HTML approximation.</p><div class="slide" style="background:'
            + brand["colours"]["background"]
            + '">'
        )
        for shape in slide.shapes:
            style = f"left:{shape.left / prs.slide_width * 100:.3f}%;top:{shape.top / prs.slide_height * 100:.3f}%;width:{shape.width / prs.slide_width * 100:.3f}%;height:{shape.height / prs.slide_height * 100:.3f}%;"
            content = ""
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    size = p.font.size.pt if p.font.size is not None else 14
                    content += (
                        '<p style="font-size:' + str(min(size, 30)) + 'px">' + esc(p.text) + "</p>"
                    )
            elif shape.has_table:
                content = table_html(
                    [[cell.text for cell in row.cells] for row in shape.table.rows]
                )
            elif shape.has_chart:
                categories = [c.label for c in shape.chart.plots[0].categories]
                values = list(shape.chart.series[0].values)
                maximum = max([abs(float(v)) for v in values if v is not None] or [1]) or 1
                content = '<svg viewBox="0 0 500 380" role="img" aria-label="Native chart data">'
                for i, (category, value) in enumerate(zip(categories, values, strict=True)):
                    if value is None:
                        continue
                    width = abs(float(value)) / maximum * 250
                    content += f'<text x="5" y="{35 + i * 85}">{esc(category)}</text><rect x="5" y="{45 + i * 85}" width="{width}" height="24" fill="{brand["colours"]["accent"]}"/><text x="{width + 12}" y="{63 + i * 85}">{value:g}</text>'
                content += "</svg>"
            elif shape.shape_type == 13:
                content = (
                    '<img alt="Embedded local logo" style="width:100%;height:100%;object-fit:contain" src="data:image/png;base64,'
                    + base64.b64encode(shape.image.blob).decode()
                    + '">'
                )
            body.append('<div class="shape" style="' + style + '">' + content + "</div>")
        body.append("</div>")
    elif native.suffix == ".docx":
        doc = Document(native)
        body.append("<h2>" + esc(doc.core_properties.title or native.stem) + "</h2>")
        for p in doc.paragraphs[:30]:
            tag = "h2" if p.style.name.startswith("Heading") else "p"
            body.append("<" + tag + ">" + esc(p.text) + "</" + tag + ">")
        for table in doc.tables[:3]:
            body.append(table_html([[c.text for c in row.cells] for row in table.rows]))
    else:
        raise ValueError("Preview supports native DOCX, XLSX or PPTX only")
    heading = (
        "HTML preview of generated " + native.suffix[1:].upper() + " — not an Office rendering"
    )
    metadata = {
        "source_path": str(native.relative_to(Path.cwd()))
        if native.is_relative_to(Path.cwd())
        else native.name,
        "source_sha256": digest(native),
        "preview_kind": "HTML approximation of actual native contents; no Office pagination claim",
        "slide_number": index + 1 if native.suffix == ".pptx" else None,
        "tool": tool,
        "parser_version": version(
            {".xlsx": "openpyxl", ".pptx": "python-pptx", ".docx": "python-docx"}[native.suffix]
        ),
    }
    document = (
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'
        + esc(heading)
        + "</title><style>"
        + STYLE
        + css_brand(brand)
        + '</style><main><div class="banner"><span class="native-label">'
        + esc(brand["display_name"])
        + "</span><h1>"
        + heading
        + "</h1><p>SYNTHETIC · DRAFT · DETERMINISTIC · Accountable reviewer required</p></div>"
        + "".join(body)
        + "<footer>"
        + esc(brand_footer(brand))
        + " · Banking Agent Kit<br>Native source SHA-256: "
        + metadata["source_sha256"]
        + "</footer></main></html>"
    )
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(document)
    write_json(destination.with_suffix(".source.json"), metadata)
    return destination
