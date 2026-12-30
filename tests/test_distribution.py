import json
import re
import zipfile
from html.parser import HTMLParser
from pathlib import Path

import jsonschema
import pytest

from banking_agents.common import WorkflowError, read_json
from banking_agents.exporter import export_skill
from banking_agents.inputs import INPUTS
from banking_agents.registry import catalogue, package
from banking_agents.schema_subset import check_supported, validate_contract
from banking_agents.site import build_site
from banking_agents.validate import validate

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("workflow_id", [*INPUTS, "032"])
def test_deterministic_archives_and_dependency_closure(workflow_id, tmp_path):
    one = export_skill(ROOT, workflow_id, tmp_path / "one.zip")
    two = export_skill(ROOT, workflow_id, tmp_path / "two.zip")
    assert one.read_bytes() == two.read_bytes()
    with zipfile.ZipFile(one) as z:
        assert "SKILL.md" in z.namelist()
        assert not any(
            n.endswith("AGENTS.md") or ".env" in n or "__pycache__" in n for n in z.namelist()
        )
        assert b"pydantic" not in z.read("scripts/banking_agents/portable.py")
        assert "scripts/banking_agents/credit.py" in z.namelist()
        assert "instruction.md" in z.namelist()


@pytest.mark.parametrize("workflow_id", [*INPUTS, "032"])
def test_portable_schema_accepts_source_contracts(workflow_id):
    pkg = package(ROOT, workflow_id)
    for name in ("input", "output"):
        check_supported(read_json(pkg / f"{name}.schema.json"))
    data = read_json(pkg / "examples/input.json")
    schema = read_json(pkg / "input.schema.json")
    validate_contract(data, schema)
    # Both implementations reject a missing required top-level field.
    data.pop(next(iter(schema["required"])))
    with pytest.raises(WorkflowError, match="missing required"):
        validate_contract(data, schema)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(data, schema)


def test_portable_schema_rejects_unknown_keywords_and_nonboolean_synthetic():
    with pytest.raises(WorkflowError, match="Unsupported"):
        check_supported({"not": {"type": "null"}})
    schema = read_json(package(ROOT, "032") / "input.schema.json")
    data = read_json(package(ROOT, "032") / "examples/input.json")
    data["synthetic"] = 1
    with pytest.raises(WorkflowError, match="constant"):
        validate_contract(data, schema)
    with pytest.raises(WorkflowError, match="text length"):
        validate_contract({"": 1}, {"type": "object", "propertyNames": {"minLength": 1}})


@pytest.mark.parametrize(
    "workflow_id,path,value",
    [
        ("001", ["max_days"], 99),
        ("001", ["bank", 0, "amount"], "NaN"),
        ("008", ["procedures", 0, "approved"], "true"),
        ("008", ["procedures", 0, "roles"], []),
        ("012", ["terms", "max_presentation_days"], 1.5),
        ("012", ["terms", "currency"], "gbp"),
        ("021", ["actions", 0, "status"], "APPROVED"),
        ("021", ["objectives"], []),
        ("022", ["prior", "service_incidents"], "4"),
        ("022", ["prior", "period"], "2025"),
        ("027", ["clients", 0, "exposure"], 54000000),
        ("027", ["horizon_days"], True),
        ("031", ["mapping"], {"": "assets"}),
        ("031", ["mapping"], {"bank_assets": "not-a-category"}),
        ("033", ["definition", "formula"], "arbitrary Python expression"),
        ("033", ["adjustments", 0, "name"], ""),
        ("091", ["required_fields", "signatory identity"], []),
        ("091", ["documents", 0, "expires"], "tomorrow"),
        ("032", ["facts", "revenue", "amount"], 120000000),
        ("032", ["borrower_type"], "bank"),
    ],
)
def test_portable_validation_agrees_on_nested_invalid_contracts(workflow_id, path, value):
    pkg = package(ROOT, workflow_id)
    data = read_json(pkg / "examples/input.json")
    node = data
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    schema = read_json(pkg / "input.schema.json")
    with pytest.raises(WorkflowError):
        validate_contract(data, schema)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(data, schema)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src"):
                self.targets.append(value)


def test_static_catalogue_has_100_pages_and_resolving_downloads(tmp_path):
    site = tmp_path / "site"
    index = build_site(ROOT, site)
    assert len(list(site.glob("[0-9][0-9][0-9].html"))) == len(catalogue(ROOT)["use_cases"])
    assert "0 live models evaluated" in index.read_text()
    assert "No installation route" in (site / "100.html").read_text()
    for page in site.glob("*.html"):
        parser = Links()
        parser.feed(page.read_text())
        for target in parser.targets:
            if not target.startswith(("https://", "#")):
                assert (page.parent / target).is_file(), (page, target)
    assert (site / "examples/032/credit-memo.docx").is_file()


def test_catalogue_filters_actual_available_formats_not_unimplemented_pdf(tmp_path):
    site = tmp_path / "site"
    index = build_site(ROOT, site)
    embedded = re.search(
        r'<script id="catalogue-data" type="application/json">(.*?)</script>', index.read_text()
    )
    assert embedded is not None
    row = next(row for row in json.loads(embedded.group(1)) if row["id"] == "032")
    assert row["output_format"] == "docx, json"
    assert row["input_format"] == "JSON, CSV"
    assert "pdf" in {o["format"] for o in row["outputs"]}  # Preserve the proposal separately.


def test_manifest_cannot_declare_nonexistent_business_functions(tmp_path):
    import shutil

    import yaml

    for relative in (
        "catalogue/catalogue.json",
        "docs/design/build-pack/catalogue.json",
        "schemas/catalogue.schema.json",
        "schemas/manifest.schema.json",
    ):
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, target)
    pkg = package(ROOT, "032")
    target = tmp_path / pkg.relative_to(ROOT)
    target.mkdir(parents=True)
    manifest = yaml.safe_load((pkg / "agent.yaml").read_text())
    manifest["required_tools"] = ["unimplemented_arbitrary_execution"]
    (target / "agent.yaml").write_text(json.dumps(manifest))
    with pytest.raises(WorkflowError, match="unimplemented business function"):
        validate(tmp_path)
