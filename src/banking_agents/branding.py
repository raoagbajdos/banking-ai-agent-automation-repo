"""Offline branding validation with standard-library dependencies only."""

import base64
import copy
import html
import json
import re
import struct
from functools import lru_cache
from pathlib import Path

from .common import WorkflowError, digest, read_json

DEFAULT = {
    "schema_version": "1.0",
    "display_name": "Banking Agent Kit",
    "short_name": "Banking Agent Kit",
    "logo": None,
    "colours": {
        "primary": "#153C57",
        "accent": "#187584",
        "text": "#253747",
        "background": "#F5F7F9",
    },
    "font_family": "Calibri",
    "font_fallback": "Arial",
    "footer": "Draft for accountable human review",
    "website": "",
    "contact": "",
}


@lru_cache(maxsize=1)
def local_font_names():
    """Inspect local font filenames only; never fetch fonts or assume a tenant inventory."""
    names = set()
    for folder in [
        Path("/System/Library/Fonts"),
        Path("/Library/Fonts"),
        Path("/usr/share/fonts"),
        Path("C:/Windows/Fonts"),
        Path("/Applications/Microsoft Word.app/Contents/Resources/DFonts"),
    ]:
        if folder.is_dir():
            for path in folder.rglob("*"):
                if path.suffix.lower() in (".ttf", ".otf", ".ttc"):
                    names.add(re.sub("[^a-z0-9]", "", path.stem.lower()))
    return names


def load_brand(path: Path | None = None, root: Path | None = None) -> dict:
    if path is None and root is not None and (root / "branding/default.json").is_file():
        path = root / "branding/default.json"
    profile = copy.deepcopy(DEFAULT) if path is None else read_json(path)
    if set(profile) != set(DEFAULT) or profile["schema_version"] != "1.0":
        raise WorkflowError("Brand profile must use the documented 1.0 fields")
    for key in (
        "display_name",
        "short_name",
        "font_family",
        "font_fallback",
        "footer",
        "website",
        "contact",
    ):
        value = profile[key]
        limit = 40 if key == "short_name" else 200
        if not isinstance(value, str) or len(value) > limit or any(ord(c) < 32 for c in value):
            raise WorkflowError("Invalid brand text: " + key)
    if not profile["display_name"] or not profile["short_name"]:
        raise WorkflowError("Brand display and short name are required")
    for key in ("font_family", "font_fallback"):
        if not re.fullmatch(r"[A-Za-z0-9 ._-]{1,60}", profile[key]):
            raise WorkflowError("Invalid local font family")
    if not isinstance(profile["colours"], dict) or set(profile["colours"]) != set(
        DEFAULT["colours"]
    ):
        raise WorkflowError("Brand colours must define primary, accent, text and background")
    if any(
        not isinstance(v, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", v)
        for v in profile["colours"].values()
    ):
        raise WorkflowError("Brand colours must be six-digit hex colours")
    logo = profile["logo"]
    if logo is not None and not isinstance(logo, str):
        raise WorkflowError("Logo must be a relative local PNG path or null")
    profile["_logo_path"] = None
    profile["_logo_status"] = "not-selected"
    if logo:
        relative = Path(logo)
        if (
            path is None
            or relative.is_absolute()
            or ".." in relative.parts
            or relative.suffix.lower() != ".png"
            or ":" in logo
            or "\\" in logo
        ):
            raise WorkflowError(
                "Logo path must be a safe relative PNG beneath the profile directory"
            )
        candidate = path.parent / relative
        if not candidate.resolve().is_relative_to(path.parent.resolve()) or candidate.is_symlink():
            raise WorkflowError("Logo escapes the local profile directory")
        if candidate.is_file():
            if candidate.stat().st_size > 262144:
                raise WorkflowError("Logo exceeds 256 KiB")
            raw = candidate.read_bytes()
            if (
                len(raw) > 262144
                or len(raw) < 24
                or raw[:8] != b"\x89PNG\r\n\x1a\n"
                or raw[12:16] != b"IHDR"
            ):
                raise WorkflowError("Logo must be a PNG no larger than 256 KiB")
            width, height = struct.unpack(">II", raw[16:24])
            if not 0 < width <= 2048 or not 0 < height <= 2048:
                raise WorkflowError("Logo dimensions outside bounds")
            profile["_logo_path"] = str(candidate.resolve())
            profile["_logo_status"] = "available"
        else:
            profile["_logo_status"] = "missing; text fallback"
    primary = re.sub("[^a-z0-9]", "", profile["font_family"].lower())
    profile["_font"] = (
        profile["font_family"]
        if any(name.startswith(primary) for name in local_font_names())
        else profile["font_fallback"]
    )
    return profile


def public_brand(brand):
    return {key: brand[key] for key in DEFAULT}


def brand_signature(brand):
    import hashlib

    payload = json.dumps(public_brand(brand), sort_keys=True).encode()
    if brand.get("_logo_path"):
        payload += digest(Path(brand["_logo_path"])).encode()
    return hashlib.sha256(payload).hexdigest()


def css_brand(brand):
    c = brand["colours"]
    return f"body{{color:{c['text']};background:{c['background']};font-family:'{brand['font_family']}','{brand['font_fallback']}',sans-serif}}a,h1,h2{{color:{c['primary']}}}.notice{{border-color:{c['accent']}}}"


def brand_footer(brand):
    return " · ".join(t for t in [brand["footer"], brand["website"], brand["contact"]] if t)


def apply_docx_brand(doc, brand=None):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt, RGBColor

    brand = brand or load_brand()
    for name in ("Normal", "Title", "Subtitle", "Heading 1", "Heading 2"):
        style = doc.styles[name]
        style.font.name = brand.get("_font", brand["font_family"])
        style.font.color.rgb = RGBColor.from_string(
            brand["colours"]["primary" if name != "Normal" else "text"][1:]
        )
    for section in doc.sections:
        header = section.header.paragraphs[0]
        header.text = brand["short_name"] + " / SYNTHETIC • DRAFT • DETERMINISTIC"
        if brand.get("_logo_path"):
            header.add_run().add_picture(brand["_logo_path"], width=Inches(0.35))
        header.style = doc.styles["Normal"]
        header.runs[0].font.size = Pt(9)
        section.footer.paragraphs[0].text = (
            brand_footer(brand) + " | Banking Agent Kit · Human review required"
        )
    doc.core_properties.author = brand["display_name"]
    for table in doc.tables:
        for ri, row in enumerate(table.rows):
            for cell in row.cells:
                if ri == 0:
                    shading = OxmlElement("w:shd")
                    shading.set(qn("w:fill"), brand["colours"]["primary"][1:])
                    cell._tc.get_or_add_tcPr().append(shading)
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.name = brand.get("_font", brand["font_family"])
                        run.font.color.rgb = RGBColor.from_string(
                            "FFFFFF" if ri == 0 else brand["colours"]["text"][1:]
                        )


def brand_html_header(brand):
    logo = ""
    if brand.get("_logo_path"):
        logo = (
            '<img width="100" alt="Local organisation logo" src="data:image/png;base64,'
            + base64.b64encode(Path(brand["_logo_path"]).read_bytes()).decode()
            + '">'
        )
    return '<p class="brand">' + logo + " " + html.escape(brand["display_name"]) + "</p>"
