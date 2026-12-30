"""Fictional industrial-corporate definition set only. Arithmetic never uses a model."""

import csv
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from .common import WorkflowError, bounded_text, digest, read_json
from .contracts import Check, Evidence, Metric, Result

DEFINITIONS = {
    "net_debt": "drawn debt principal excluding leases minus unrestricted cash",
    "net_leverage": "net_debt / reported EBITDA",
    "interest_coverage": "EBIT / interest_expense",
}


def rounded(value: Decimal) -> str:
    return str(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def calculate_credit_metrics(data: dict, source_dir: Path) -> Result:
    """Reconcile typed facts to bounded local evidence, then apply supplied definitions."""
    for text in [data["borrower"], *data["known_missing_information"]]:
        bounded_text(text)
    csv_path = source_dir / "borrower-facts.csv"
    terms_path = source_dir / "terms.json"
    if csv_path.stat().st_size > 1_000_000:
        raise WorkflowError("Source CSV exceeds 1 MB")
    with csv_path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 6 or len({r["source_id"] for r in rows}) != 6:
        raise WorkflowError("Expected six uniquely identified financial source rows")
    by_id = {r["source_id"]: (i + 2, r) for i, r in enumerate(rows)}
    terms = read_json(terms_path)
    if terms["borrower"] != data["borrower"] or terms["period"] != data["period"]:
        raise WorkflowError("Covenant entity or test period mismatch")
    if terms["definitions"] != data["definitions"]:
        raise WorkflowError(
            "Conflicting covenant evidence: supplied definitions differ from terms.json"
        )
    if any(data["definitions"][key] != value for key, value in DEFINITIONS.items()):
        raise WorkflowError(
            "Unsupported covenant definition; clarification and a new calculation implementation required"
        )
    evidence = []
    facts = {}
    for name, fact in data["facts"].items():
        if fact["source_id"] not in by_id:
            raise WorkflowError(f"Unresolved financial source: {fact['source_id']}")
        line, row = by_id[fact["source_id"]]
        for key in ("currency", "unit", "period", "borrower"):
            if row[key] != data[key]:
                raise WorkflowError(f"Source {fact['source_id']}: {key} mismatch")
        if row["measure"] != name or row["synthetic"] != "true":
            raise WorkflowError(f"Source {fact['source_id']}: measure or synthetic marker mismatch")
        if Decimal(row["amount"]) != Decimal(fact["amount"]):
            raise WorkflowError(f"Conflicting evidence for {name}: input and source amounts differ")
        facts[name] = Decimal(fact["amount"])
        if not facts[name].is_finite():
            raise WorkflowError(f"Non-finite financial amount: {name}")
        if (
            name in ("total_debt", "unrestricted_cash", "interest_expense", "revenue")
            and facts[name] < 0
        ):
            raise WorkflowError(f"Negative {name} needs clarification; no sign reversal is applied")
        evidence.append(
            Evidence(
                source_id=fact["source_id"],
                document=csv_path.name,
                version=row["source_version"],
                locator=f"row {line}, measure {name}",
                sha256=digest(csv_path),
            )
        )
    definition_id = data["definitions"]["source_id"]
    if definition_id in by_id:
        raise WorkflowError("Definition source ID collides with a financial source ID")
    evidence.append(
        Evidence(
            source_id=definition_id,
            document=terms_path.name,
            version=terms["version"],
            locator="/definitions",
            sha256=digest(terms_path),
            kind="assumed",
        )
    )
    f = data["facts"]

    def metric(name, value, unit, formula, keys, reason=None):
        return Metric(
            name=name,
            value=rounded(value) if value is not None else None,
            unit=unit,
            status="computed" if value is not None else "unavailable",
            formula=formula,
            source_ids=[f[key]["source_id"] for key in keys] + [definition_id],
            reason=reason,
        )

    debt = facts["total_debt"] - facts["unrestricted_cash"]
    leverage = debt / facts["ebitda"] if facts["ebitda"] > 0 else None
    coverage = facts["ebit"] / facts["interest_expense"] if facts["interest_expense"] > 0 else None
    maximum = Decimal(data["definitions"]["max_net_leverage"])
    metrics = [
        metric(
            "net_debt",
            debt,
            data["currency"],
            "total_debt - unrestricted_cash",
            ["total_debt", "unrestricted_cash"],
        ),
        metric(
            "net_leverage",
            leverage,
            "x",
            "(total_debt - unrestricted_cash) / ebitda",
            ["total_debt", "unrestricted_cash", "ebitda"],
            "Non-positive EBITDA; net leverage unavailable" if leverage is None else None,
        ),
        metric(
            "interest_coverage",
            coverage,
            "x",
            "ebit / interest_expense",
            ["ebit", "interest_expense"],
            "Zero interest expense; coverage unavailable" if coverage is None else None,
        ),
        metric(
            "ratio_headroom",
            maximum - leverage if leverage is not None else None,
            "x",
            "max_net_leverage - net_leverage",
            ["total_debt", "unrestricted_cash", "ebitda"],
            "Leverage unavailable" if leverage is None else None,
        ),
    ]
    checks = [
        Check(
            name="source_reconciliation",
            status="pass",
            detail="All six amounts match the supplied source rows and scope",
            source_ids=list(by_id),
        )
    ]
    checks.append(
        Check(
            name="fictional_limit_comparison",
            status="unavailable"
            if leverage is None
            else "pass"
            if leverage <= maximum
            else "warning",
            detail="Unavailable"
            if leverage is None
            else "Within supplied fictional limit; other terms unassessed"
            if leverage <= maximum
            else "Exceeds supplied fictional limit; specialist review required",
            source_ids=[
                definition_id,
                f["total_debt"]["source_id"],
                f["unrestricted_cash"]["source_id"],
                f["ebitda"]["source_id"],
            ],
        )
    )
    limitations = [
        "Deterministic synthetic demonstration; no model has drafted or evaluated this memo.",
        "Only the supplied industrial-corporate definition set is implemented; no universal covenant rule.",
        "No lending decision, internal rating or overall covenant compliance determination has been made.",
        *data["known_missing_information"],
    ]
    for m in metrics:
        if m.reason:
            limitations.append(m.reason)
    return Result(
        workflow_id="032",
        status="partial" if any(m.value is None for m in metrics) else "draft",
        subject=data["borrower"],
        metrics=metrics,
        checks=checks,
        evidence=evidence,
        limitations=limitations,
    )
