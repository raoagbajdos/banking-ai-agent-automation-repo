"""Independent arithmetic oracles and domain-specific difficult cases."""

import csv
import json
import shutil
from pathlib import Path
from unittest.mock import patch

import pytest
from jsonschema import ValidationError

from banking_agents.common import WorkflowError, read_json
from banking_agents.credit import calculate_credit_metrics
from banking_agents.registry import package
from banking_agents.runner import run
from banking_agents.validate import validate

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def fixture(tmp_path):
    source = tmp_path / "sources"
    shutil.copytree(package(ROOT, "032") / "examples", source)
    return read_json(source / "input.json"), source


def change_amount(data, source, name, value):
    data["facts"][name]["amount"] = value
    with (source / "borrower-facts.csv").open(newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)
    for row in rows:
        if row["measure"] == name:
            row["amount"] = value
    with (source / "borrower-facts.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def test_original_expected_arithmetic_and_lineage(fixture):
    data, source = fixture
    result = calculate_credit_metrics(data, source)
    expected = read_json(source / "expected-metrics.json")["metrics"]
    for actual, oracle in zip(result.metrics, expected, strict=True):
        assert actual.model_dump(exclude={"reason", "source_ids"}) == {
            k: v for k, v in oracle.items() if k != "source_ids"
        }
        assert set(actual.source_ids) == set(oracle["source_ids"])
    ids = {e.source_id for e in result.evidence}
    assert all(set(m.source_ids) <= ids for m in result.metrics)
    assert result.review_required and result.mode == "deterministic"


@pytest.mark.parametrize(
    "name,value,unavailable",
    [
        ("ebitda", "0.00", "net_leverage"),
        ("ebitda", "-1.00", "net_leverage"),
        ("interest_expense", "0.00", "interest_coverage"),
    ],
)
def test_unavailable_denominators(fixture, name, value, unavailable):
    data, source = fixture
    change_amount(data, source, name, value)
    result = calculate_credit_metrics(data, source)
    m = next(m for m in result.metrics if m.name == unavailable)
    assert m.value is None and m.status == "unavailable" and m.reason
    assert result.status == "partial"


@pytest.mark.parametrize("name", ["total_debt", "unrestricted_cash", "interest_expense", "revenue"])
def test_negative_amounts_not_silently_normalised(fixture, name):
    data, source = fixture
    change_amount(data, source, name, "-1.00")
    with pytest.raises(WorkflowError, match="Negative"):
        calculate_credit_metrics(data, source)


@pytest.mark.parametrize(
    "field,value",
    [
        ("currency", "USD"),
        ("period", "FY2025"),
        ("unit", "thousands"),
        ("borrower", "Another fictional entity"),
    ],
)
def test_scope_mismatch(fixture, field, value):
    data, source = fixture
    data[field] = value
    with pytest.raises(WorkflowError, match="mismatch"):
        calculate_credit_metrics(data, source)


def test_conflicting_sources(fixture):
    data, source = fixture
    data["facts"]["ebitda"]["amount"] = "1.00"
    with pytest.raises(WorkflowError, match="Conflicting evidence for ebitda"):
        calculate_credit_metrics(data, source)


def test_unsupported_supplied_definition(fixture):
    data, source = fixture
    data["definitions"]["net_debt"] = "include leases and restricted cash"
    terms = read_json(source / "terms.json")
    terms["definitions"] = data["definitions"]
    (source / "terms.json").write_text(json.dumps(terms))
    with pytest.raises(WorkflowError, match="Unsupported covenant definition"):
        calculate_credit_metrics(data, source)


def test_unrounded_limit_comparison(fixture):
    data, source = fixture
    # 54,000,001 / 18,000,000 exceeds 3 even though display rounds to 3.00.
    change_amount(data, source, "total_debt", "63000001.00")
    result = calculate_credit_metrics(data, source)
    assert result.metrics[1].value == "3.00"
    assert result.checks[-1].status == "warning"


def test_missing_mandatory_input(fixture, tmp_path):
    data, source = fixture
    del data["facts"]["ebitda"]
    path = source / "input.json"
    path.write_text(json.dumps(data))
    with pytest.raises(ValidationError, match="ebitda"):
        run(ROOT, "032", path, tmp_path / "out", mode="deterministic")


def test_actual_docx_evidence_and_pdf_partial(fixture, tmp_path):
    data, source = fixture
    out = tmp_path / "out"
    result = run(ROOT, "032", source / "input.json", out, mode="deterministic")
    from docx import Document

    doc = Document(out / "credit-memo.docx")
    assert doc.tables[0].rows[1].cells[1].text == "120000000.00"
    assert "2.50 x" in "\n".join(p.text for p in doc.paragraphs)
    assert len(read_json(out / "evidence.json")) == 7
    assert result.status == "partial" and not list(out.glob("*.pdf"))
    record = read_json(out / "run.json")
    assert record["instruction_sha256"] and record["source_sha256"]
    assert record["provider"] == "none" and record["reviewer_decisions"] == []


def test_render_failure_releases_only_failed_record(fixture, tmp_path):
    _, source = fixture
    out = tmp_path / "out"
    with patch("banking_agents.runner.render_credit_memo", side_effect=OSError("disk full")):
        with pytest.raises(OSError, match="disk full"):
            run(ROOT, "032", source / "input.json", out, mode="deterministic")
    assert [p.name for p in out.iterdir()] == ["run.json"]
    assert read_json(out / "run.json")["status"] == "failed"


def test_live_does_not_fallback(fixture, tmp_path):
    _, source = fixture
    with pytest.raises(WorkflowError, match="Live mode is unavailable"):
        run(ROOT, "032", source / "input.json", tmp_path / "out", mode="live")


def test_unsafe_id_and_catalogue_only_rejected():
    with pytest.raises(WorkflowError):
        package(ROOT, "../../032")
    with pytest.raises(WorkflowError, match="catalogue-only"):
        package(ROOT, "100")


def test_catalogue_and_package_validation():
    assert "100 IDs" in validate(ROOT)
