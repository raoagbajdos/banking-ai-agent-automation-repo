import copy
import json
from pathlib import Path

import pytest
from docx import Document
from openpyxl import load_workbook
from pptx import Presentation

from banking_agents.branding import DEFAULT, load_brand
from banking_agents.discovery import implemented_ids
from banking_agents.registry import package
from banking_agents.runner import run
from banking_agents.site import build_site

ROOT = Path(__file__).resolve().parents[1]
IMPLEMENTED = implemented_ids(ROOT)


@pytest.mark.parametrize("wid", IMPLEMENTED)
def test_default_and_fictional_branding_never_changes_financial_results(wid, tmp_path):
    p = package(ROOT, wid)
    default = run(ROOT, wid, p / "examples/input.json", tmp_path / "default", mode="deterministic")
    custom = run(
        ROOT,
        wid,
        p / "examples/input.json",
        tmp_path / "fictional",
        mode="deterministic",
        brand_path=ROOT / "branding/fictional.json",
    )
    assert default.model_dump(exclude={"artifacts"}) == custom.model_dump(exclude={"artifacts"})
    assert default.artifacts[0].sha256 != custom.artifacts[0].sha256
    for artifact in custom.artifacts:
        path = tmp_path / "fictional" / artifact.name
        if artifact.format == "docx":
            doc = Document(path)
            assert doc.core_properties.author == "Harbour Example Treasury (fictional)"
            assert "Harbour Example" in doc.sections[0].header.paragraphs[0].text
            assert "SYNTHETIC" in doc.sections[0].header.paragraphs[0].text
        elif artifact.format == "xlsx":
            book = load_workbook(path)
            assert book.properties.creator == "Harbour Example Treasury (fictional)"
            assert book["Metrics"]["A1"].fill.fgColor.rgb == "FF542963"
        elif artifact.format == "pptx":
            prs = Presentation(path)
            assert prs.core_properties.author == "Harbour Example Treasury (fictional)"
        elif artifact.format == "html":
            assert "Harbour Example Treasury (fictional)" in path.read_text()


@pytest.mark.parametrize("wid", IMPLEMENTED)
def test_native_masters_are_editable_useful_and_missing_values_are_unavailable(wid):
    p = package(ROOT, wid)
    manifest = json.loads((p / "agent.yaml").read_text())
    assert (p / manifest["field_dictionary"]).stat().st_size > 600
    assert manifest["native_templates"]
    for fmt, relative in manifest["native_templates"].items():
        target = p / relative
        if fmt == "xlsx":
            book = load_workbook(target, data_only=True)
            assert {"Inputs", "Calculations", "Metrics", "Checks", "Evidence"} <= set(
                book.sheetnames
            )
            assert all(row[1].value == "UNAVAILABLE" for row in list(book["Metrics"].rows)[1:])
            assert all(row[1].value is None for row in list(book["Inputs"].rows)[1:])
            assert book["Inputs"].freeze_panes == "A2"
        elif fmt == "docx":
            doc = Document(target)
            assert doc.tables and len(doc.paragraphs) > 8
            assert "Your organisation" in doc.sections[0].header.paragraphs[0].text
        elif fmt == "pptx":
            prs = Presentation(target)
            assert len(prs.slides) > 3
            assert any(s.has_table for slide in prs.slides for s in slide.shapes)
            assert any(s.has_chart for slide in prs.slides for s in slide.shapes)
            assert any(
                "Your organisation" in s.text
                for slide in prs.slides
                for s in slide.shapes
                if s.has_text_frame
            )


def test_long_name_and_missing_optional_logo_remain_usable(tmp_path):
    profile = copy.deepcopy(DEFAULT)
    profile["display_name"] = "Fictional organisation with a long name " * 4
    profile["short_name"] = "Long fictional organisation"
    profile["logo"] = "assets/missing.png"
    p = tmp_path / "brand.json"
    p.write_text(json.dumps(profile))
    assert load_brand(p)["_logo_path"] is None
    pkg = package(ROOT, "081")
    r = run(
        ROOT,
        "081",
        pkg / "examples/input.json",
        tmp_path / "out",
        mode="deterministic",
        brand_path=p,
    )
    assert next(m.value for m in r.metrics if m.name == "A1_projected_cash") == "80.00"
    doc = Document(tmp_path / "out/draft.docx")
    assert doc.core_properties.author == profile["display_name"]


@pytest.mark.parametrize(
    "field,value",
    [
        ("logo", "../secret.png"),
        ("logo", "https://example.invalid/logo.png"),
        ("logo", "/tmp/logo.png"),
        (
            "colours",
            {"primary": "#abc", "accent": "#123456", "text": "#123456", "background": "#123456"},
        ),
        ("font_family", "Arial; background:url(https://example.invalid)"),
        ("unexpected", "extra"),
    ],
)
def test_branding_rejects_unsafe_paths_and_styles(tmp_path, field, value):
    profile = copy.deepcopy(DEFAULT)
    profile[field] = value
    p = tmp_path / "brand.json"
    p.write_text(json.dumps(profile))
    with pytest.raises(ValueError):
        load_brand(p)


def test_branding_is_text_and_no_remote_assets_are_fetched(tmp_path):
    profile = copy.deepcopy(DEFAULT)
    profile["display_name"] = '<script>alert("bad")</script>'
    profile["footer"] = '=HYPERLINK("https://example.invalid") &P'
    profile["website"] = "<img src=x onerror=alert(1)>"
    p = tmp_path / "brand.json"
    p.write_text(json.dumps(profile))
    site = tmp_path / "site"
    build_site(ROOT, site, brand_path=p)
    text = (site / "index.html").read_text()
    assert '<script>alert("bad")</script>' not in text and "&lt;script&gt;" in text
    assert "<img src=x" not in text and "&lt;img" in text
    pkg = package(ROOT, "101")
    run(
        ROOT,
        "101",
        pkg / "examples/input.json",
        tmp_path / "out",
        mode="deterministic",
        brand_path=p,
    )
    book = load_workbook(tmp_path / "out/draft.xlsx")
    assert book["Metrics"]["A2"].data_type == "s"


def test_brand_colours_logo_and_profile_text_in_catalogue(tmp_path):
    site = tmp_path / "site"
    build_site(ROOT, site, brand_path=ROOT / "branding/fictional.json")
    text = (site / "index.html").read_text()
    assert "Harbour Example Treasury (fictional)" in text and "#542963" in text
    assert (site / "brand-assets/logo.png").is_file()
