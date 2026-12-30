"""Independent domain assertions for the complete eight-workflow batch."""

import copy
import json
from pathlib import Path

import pytest
from openpyxl import load_workbook
from pptx import Presentation

from banking_agents.common import read_json
from banking_agents.input_registry import ALL_INPUTS
from banking_agents.registry import catalogue, package
from banking_agents.runner import run
from banking_agents.workflows import execute

ROOT = Path(__file__).resolve().parents[1]
NEW_IDS = ("081", "082", "085", "090", "101", "102", "103", "104")


def fixture(wid):
    return read_json(package(ROOT, wid) / "examples/input.json")


@pytest.fixture
def evaluate(tmp_path):
    def evaluate_case(wid, data=None):
        data = copy.deepcopy(data if data is not None else fixture(wid))
        ALL_INPUTS[wid].model_validate(data)
        path = tmp_path / (wid + "-input.json")
        path.write_text(json.dumps(data))
        return execute(wid, data, path)

    return evaluate_case


def values(result):
    return {m.name: m.value for m in result.metrics}


@pytest.mark.parametrize("wid", NEW_IDS)
def test_distinct_independent_oracles_and_lineage(wid, evaluate):
    result = evaluate(wid)
    assert (
        values(result)
        == read_json(package(ROOT, wid) / "examples/expected-metrics.json")["metrics"]
    )
    ids = {e.source_id for e in result.evidence}
    for claim in [*result.metrics, *result.entries, *result.checks]:
        assert set(claim.source_ids) <= ids
    for table in result.tables:
        for row in table.rows:
            assert row.source_ids and set(row.source_ids) <= ids
    assert result.review_required and result.mode == "deterministic"


def test_additive_catalogue_keeps_original_core_and_explicit_new_batch():
    active = catalogue(ROOT)
    original = read_json(ROOT / "docs/design/build-pack/catalogue.json")["use_cases"]
    assert len(active["use_cases"]) == 104 and len(active["departments"]) == 11
    for old, new in zip(original, active["use_cases"][: len(original)], strict=True):
        assert all(old[k] == new[k] for k in ("id", "name", "slug", "department", "priority"))
    assert [r["id"] for r in active["use_cases"][len(original) :]] == ["101", "102", "103", "104"]
    assert all(
        r["priority"] == "P1" and r["department"] == "Trading & desk support"
        for r in active["use_cases"][len(original) :]
    )
    assert (
        sum(r["implementation_status"] == "deterministic-demo" for r in active["use_cases"]) == 18
    )
    assert sum(r["implementation_status"] == "catalogue-only" for r in active["use_cases"]) == 86
    assert next(r for r in active["use_cases"] if r["id"] == "090")["priority"] == "P2"


def test_liquidity_excludes_restricted_already_included_and_facilities(evaluate):
    result = evaluate("081")
    got = values(result)
    assert got["A1_projected_cash"] == "80.00" and got["A1_restricted_cash"] == "30.00"
    assert result.checks[0].status == "warning"
    d = fixture("081")
    d["cutoff"] = "2026-12-30T10:00:00Z"
    assert values(evaluate("081", d))["A1_projected_cash"] == "130.00"


@pytest.mark.parametrize(
    "mutation",
    [
        lambda d: d.update(balances=[]),
        lambda d: d["balances"][0].update(amount=None),
        lambda d: d["balances"][0].update(at="2026-12-29T09:00:00Z"),
    ],
)
def test_missing_or_stale_cash_is_not_zero(evaluate, mutation):
    d = fixture("081")
    mutation(d)
    r = evaluate("081", d)
    assert r.status == "partial" and values(r)["A1_projected_cash"] is None


def test_liquidity_separates_entities_and_currencies(evaluate):
    d = fixture("081")
    d["accounts"].append(
        dict(
            id="B2",
            entity="Other fictional entity",
            currency="USD",
            buffer="0.00",
            undrawn_facility="0.00",
        )
    )
    d["balances"].append(
        dict(id="BAL2", account_id="B2", at=d["reported_at"], amount="50.00", restricted="0.00")
    )
    r = evaluate("081", d)
    assert values(r)["A1_projected_cash"] == "80.00" and values(r)["B2_projected_cash"] == "50.00"
    assert next(m for m in r.metrics if m.name == "B2_projected_cash").unit == "USD"


@pytest.mark.parametrize(
    "wid,mutation,match",
    [
        ("081", lambda d: d["balances"][0].update(restricted="999.00"), "Restricted"),
        ("081", lambda d: d["flows"][0].update(account_id="UNKNOWN"), "Unmapped"),
        ("081", lambda d: d["balances"][0].update(at="2026-12-30T10:00:00Z"), "future"),
        ("082", lambda d: d["actual"][0].update(currency="USD"), "scope mismatch"),
        ("082", lambda d: d["approved_mapping"].append(d["approved_mapping"][0]), "Duplicate"),
        ("085", lambda d: d.update(rates=[]), "at least"),
        ("085", lambda d: d["rates"][0].update(at="2026-12-29T08:55:00Z"), "Stale"),
        ("085", lambda d: d["exposures"][0].update(instrument="derivative-notional"), "cash-flow"),
        ("085", lambda d: d["scenarios"][0].update(rate_shock_fraction="-1"), "positive rate"),
        ("090", lambda d: d["snapshots"][0].update(period="2025-12-30"), "Incompatible"),
        ("090", lambda d: d["snapshots"][0].update(currency="USD"), "scope mismatch"),
        ("101", lambda d: d["components"][0].update(valuation_date="2026-12-29"), "scope mismatch"),
        ("101", lambda d: d["components"].append(d["components"][0]), "Duplicate"),
        ("102", lambda d: d["right"][0].update(currency="USD"), "scope mismatch"),
        ("103", lambda d: d["orders"][0].update(benchmark_price="0"), "denominator"),
        ("103", lambda d: d["orders"][0]["fills"][0].update(quantity="0"), "positive fill"),
        ("103", lambda d: d["orders"][0].update(instrument="option"), "cash-equity"),
        ("103", lambda d: d["orders"][0].update(multiplier="100"), "1"),
        ("103", lambda d: d["orders"][0].update(benchmark_at="2026-12-29T08:58:00Z"), "Stale"),
        ("103", lambda d: d["orders"][0].update(fee_currency="USD"), "fee currency"),
        ("104", lambda d: d["events"][0].update(at="2026-12-30T10:00:00-04:00"), "offset"),
        ("104", lambda d: d["observations"][0].update(at="2026-12-30T10:00:00Z"), "future"),
    ],
)
def test_specific_domain_and_contract_rejections(evaluate, wid, mutation, match):
    d = fixture(wid)
    mutation(d)
    with pytest.raises(ValueError, match=match):
        evaluate(wid, d)


def test_forecast_timing_requires_mapping_and_period_completeness(evaluate):
    r = evaluate("082")
    assert values(r)["period_variance"] == "-10.00"
    assert any("timing;" in e.detail and "2026-12-29 / 2026-12-30" in e.detail for e in r.entries)
    d = fixture("082")
    d["complete_through"] = "2026-12-29"
    assert values(evaluate("082", d))["period_variance"] is None
    d = fixture("082")
    d["approved_mapping"] = []
    assert len([e for e in evaluate("082", d).entries if e.category == "Unmatched items"]) == 4


def test_fx_gross_signs_and_negative_shock(evaluate):
    d = fixture("085")
    d["exposures"].append({**d["exposures"][0], "id": "NEG", "amount": "-400.00"})
    r = values(evaluate("085", d))
    assert (r["group_1_gross_positive"], r["group_1_gross_negative"], r["group_1_net"]) == (
        "1000.00",
        "-400.00",
        "600.00",
    )
    assert (
        r["group_1_base_translation"] == "510.00"
        and r["group_1_scenario_1_translation"] == "561.00"
    )
    d = fixture("085")
    d["scenarios"][0]["rate_shock_fraction"] = "-0.10"
    assert values(evaluate("085", d))["group_1_scenario_1_change"] == "-85.00"


def test_committee_unavailable_sections_and_owned_actions(evaluate):
    d = fixture("090")
    d["snapshots"] = [s for s in d["snapshots"] if s["section"] != "funding"]
    r = evaluate("090", d)
    assert r.status == "partial" and any(
        e.category == "Funding" and "Unavailable" == e.item for e in r.entries
    )
    assert any(
        e.category == "Actions"
        and "Fictional treasury reviewer" in e.detail
        and "2026-12-31" in e.detail
        for e in r.entries
    )


def test_pnl_tolerance_boundary_and_signed_fees(evaluate):
    r = evaluate("101")
    assert values(r)["unexplained_residual"] == "5.00" and values(r)["fees"] == "-10.00"
    assert r.checks[0].status == "warning"
    d = fixture("101")
    d["residual_tolerance"] = "5.00"
    assert evaluate("101", d).checks[0].status == "pass"


def test_blotter_lifecycle_duplicates_nulls_and_tolerance(evaluate):
    d = fixture("102")
    d["left"].append({**d["left"][0], "record_id": "L-NEW", "revision": 2, "price": "101"})
    assert values(evaluate("102", d))["field_mismatches"] == "2.00"
    d["right"].append({**d["right"][0], "record_id": "R-NEW", "revision": 2, "price": "101"})
    assert values(evaluate("102", d))["exact_matches"] == "1.00"
    d["left"][-1]["state"] = d["right"][-1]["state"] = "cancelled"
    assert values(evaluate("102", d))["cancelled_both"] == "1.00"
    d = fixture("102")
    d["left"].append({**d["left"][0], "record_id": "L-DUP"})
    r = evaluate("102", d)
    assert r.status == "partial" and values(r)["unresolved_duplicates"] == "1.00"
    d = fixture("102")
    d["left"][0]["quantity"] = d["right"][0]["quantity"] = None
    assert values(evaluate("102", d))["field_mismatches"] == "2.00"
    d = fixture("102")
    d["right"][1]["price"] = "50.01"
    assert values(evaluate("102", d))["exact_matches"] == "2.00"


def test_execution_sides_partial_fills_fees_and_weights(evaluate):
    r = values(evaluate("103"))
    assert r["B1_adverse_bps"] == r["S1_adverse_bps"] == "100.00"
    assert r["B1_adverse_amount"] == r["S1_adverse_amount"] == "100.00"
    assert r["B1_fill_rate"] == "50.00" and r["all_in_adverse_cost"] == "205.00"
    d = fixture("103")
    d["orders"][0]["fills"] = [
        dict(id="F-A", quantity="25", price="100", at="2026-12-30T08:59:00Z"),
        dict(id="F-B", quantity="75", price="102", at="2026-12-30T08:59:00Z"),
    ]
    d["orders"][1]["fills"][0]["quantity"] = "50"
    d["orders"][1]["order_quantity"] = "50"
    r = values(evaluate("103", d))
    assert (
        r["B1_execution_vwap"] == "101.500000" and r["benchmark_notional_weighted_bps"] == "133.33"
    )
    d["orders"][0]["order_quantity"] = None
    assert "B1_fill_rate" not in values(evaluate("103", d))


def test_brief_stale_conflict_and_time_zones(evaluate):
    d = fixture("104")
    d["max_observation_age_seconds"] = 60
    r = evaluate("104", d)
    assert r.status == "partial" and values(r)["stale_observation_count"] == "1.00"
    d = fixture("104")
    d["observations"].append(
        {**d["observations"][0], "id": "CONFLICT", "observed_value": "999 synthetic points"}
    )
    r = evaluate("104", d)
    assert values(r)["conflicting_topic_count"] == "1.00"
    assert any("America/New_York" in e.detail and "-05:00" in e.detail for e in r.entries)
    assert any(e.category == "Attributed commentary" for e in r.entries)


@pytest.mark.parametrize("wid", NEW_IDS)
def test_actual_native_files_formulas_and_editability(wid, tmp_path):
    p = package(ROOT, wid)
    out = tmp_path / wid
    r = run(ROOT, wid, p / "examples/input.json", out, mode="deterministic")
    assert r.status == "draft" and read_json(out / "run.json")["source_sha256"]
    for a in r.artifacts:
        if a.format == "xlsx":
            book = load_workbook(out / a.name, data_only=True)
            assert {"Inputs", "Calculations", "Metrics", "Checks", "Evidence"} <= set(
                book.sheetnames
            )
            for i, m in enumerate(r.metrics, 2):
                assert abs(float(book["Metrics"].cell(i, 2).value) - float(m.value)) < 0.005
            if wid == "081":
                assert book["Liquidity"]["H2"].value == 80
            if wid == "085":
                assert book["FX scenarios"]["K2"].value == 935
            if wid == "101":
                assert book["Metrics"]["B5"].value == 5
            if wid == "103":
                assert book["Execution"]["F2"].value == 100
        if a.format == "pptx":
            prs = Presentation(out / a.name)
            assert any(shape.has_table for slide in prs.slides for shape in slide.shapes)
            assert any(shape.has_chart for slide in prs.slides for shape in slide.shapes)


@pytest.mark.parametrize("wid", NEW_IDS)
def test_shipped_difficult_fixture_has_declared_outcome(wid, evaluate):
    """Exercise the packaged fixture, independently of the normal fixture oracle."""
    data = read_json(package(ROOT, wid) / "examples/difficult-input.json")
    if wid in {"085", "090", "101", "103"}:
        with pytest.raises(ValueError):
            evaluate(wid, data)
    else:
        result = evaluate(wid, data)
        assert result.status == "partial"
        assert any(check.status != "pass" for check in result.checks)
