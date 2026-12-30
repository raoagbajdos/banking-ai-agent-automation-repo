"""Bounded deterministic P0 business functions. No model, shell, SQL or network tools."""

import re
from datetime import date
from decimal import Decimal
from pathlib import Path

from .common import WorkflowError, digest
from .contracts import Check, Entry, Evidence, Metric, Result, Table, TableRow
from .credit import rounded


def day(value):
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise WorkflowError(f"Invalid calendar date: {value}") from exc


def nonnegative(value, name):
    amount = Decimal(value)
    if amount < 0:
        raise WorkflowError(f"Negative {name} requires clarification")
    return amount


def unique(values, name):
    if len(values) != len(set(values)):
        raise WorkflowError(f"Duplicate {name}; conflicting or ambiguous evidence")


class Builder:
    def __init__(self, workflow_id, data, input_path):
        self.data = data
        self.input_path = input_path
        self.result = Result(
            workflow_id=workflow_id,
            status="draft",
            subject=data["entity"],
            metrics=[],
            checks=[],
            evidence=[],
            limitations=[
                "Original synthetic deterministic demonstration; no live model evaluation.",
                "Draft for accountable human review; no external action or approval tools.",
                "Domain review pending; no host integration has been exercised.",
            ],
        )

    def sources(self, *pointers):
        ids = []
        for pointer in pointers:
            node = self.data
            for part in pointer.strip("/").split("/"):
                node = node[int(part)] if isinstance(node, list) else node[part]
            sid = "INPUT:" + pointer
            if sid not in {e.source_id for e in self.result.evidence}:
                self.result.evidence.append(
                    Evidence(
                        source_id=sid,
                        document=self.input_path.name,
                        version="synthetic-v1",
                        locator=pointer,
                        sha256=digest(self.input_path),
                    )
                )
            ids.append(sid)
        return ids

    def entry(self, category, item, detail, *pointers):
        self.result.entries.append(
            Entry(category=category, item=item, detail=detail, source_ids=self.sources(*pointers))
        )

    def metric(self, name, value, unit, formula, *pointers, reason=None):
        self.result.metrics.append(
            Metric(
                name=name,
                value=rounded(Decimal(value)) if value is not None else None,
                unit=unit,
                status="computed" if value is not None else "unavailable",
                formula=formula,
                source_ids=self.sources(*pointers),
                reason=reason,
            )
        )
        if reason:
            self.result.status = "partial"
            self.result.limitations.append(reason)
            self.check(name + " unavailable", False, reason, *pointers)

    def check(self, name, okay, detail, *pointers):
        self.result.checks.append(
            Check(
                name=name,
                status="pass" if okay else "warning",
                detail=detail,
                source_ids=self.sources(*pointers),
            )
        )

    def table(self, name, columns, numeric_columns):
        table = Table(name=name, columns=columns, numeric_columns=numeric_columns)
        self.result.tables.append(table)
        return table

    def row(self, table, values, pointers, formulas=None):
        if len(values) != len(table.columns):
            raise WorkflowError("Schedule column/value count mismatch")
        table.rows.append(
            TableRow(
                values=[str(v) if v is not None else None for v in values],
                source_ids=self.sources(*pointers),
                formulas=formulas or {},
            )
        )


def reconcile_statement(b):
    d = b.data
    tolerance = nonnegative(d["tolerance"], "matching tolerance")
    if tolerance > Decimal("1.00"):
        raise WorkflowError("Demo matching tolerance must not exceed 1.00 currency unit")
    for side in ("bank", "ledger"):
        unique([r["id"] for r in d[side]], side + " IDs")
        for r in d[side]:
            day(r["date"])
            if r["currency"] != d["currency"] or r["account"] != d["account"]:
                raise WorkflowError("Reconciliation currency/account mismatch")
    candidates = {}
    for i, bank in enumerate(d["bank"]):
        candidates[i] = [
            j
            for j, ledger in enumerate(d["ledger"])
            if bank["reference"] == ledger["reference"]
            and abs(Decimal(bank["amount"]) - Decimal(ledger["amount"])) <= tolerance
            and abs((day(bank["date"]) - day(ledger["date"])).days) <= d["max_days"]
        ]
    matched_bank, matched_ledger = set(), set()
    for i, possible in candidates.items():
        if len(possible) == 1 and sum(possible[0] in js for js in candidates.values()) == 1:
            j = possible[0]
            matched_bank.add(i)
            matched_ledger.add(j)
            b.entry(
                "Proposed matches",
                d["bank"][i]["id"] + " / " + d["ledger"][j]["id"],
                "Unique reference, signed amount within tolerance and date window. Proposal only; no ledger posting.",
                f"/bank/{i}",
                f"/ledger/{j}",
                "/tolerance",
                "/max_days",
            )
    for side, matched in (("bank", matched_bank), ("ledger", matched_ledger)):
        for i, row in enumerate(d[side]):
            if i not in matched:
                b.entry(
                    "Break register",
                    row["id"],
                    f"Unmatched or ambiguous {side} item: {row['amount']} {row['currency']}; investigate reference {row['reference']}.",
                    f"/{side}/{i}",
                )
    difference = sum((Decimal(r["amount"]) for r in d["bank"]), Decimal(0)) - sum(
        (Decimal(r["amount"]) for r in d["ledger"]), Decimal(0)
    )
    b.metric(
        "proposed_matches",
        len(matched_bank),
        "count",
        "unique mutually unambiguous candidates",
        "/bank",
        "/ledger",
        "/tolerance",
        "/max_days",
    )
    b.metric(
        "signed_balance_difference",
        difference,
        d["currency"],
        "sum(bank.amount) - sum(ledger.amount)",
        "/bank",
        "/ledger",
    )
    b.check(
        "all_items_matched",
        len(matched_bank) == len(d["bank"]) == len(d["ledger"]),
        "Unmatched and ambiguous items require an operations reviewer",
        "/bank",
        "/ledger",
    )


def procedure_guide(b, *, role="demo-operator", entity=None):
    d = b.data
    # Trusted caller context is separate from supplied procedure content. This is local only,
    # not an authenticated enterprise retrieval service.
    entity = entity or d["entity"]
    unique([p["id"] for p in d["procedures"]], "procedure IDs")
    as_of = day(d["as_of"])
    tokens = set(re.findall(r"[a-z0-9]+", d["question"].lower()))
    selected = []
    for i, p in enumerate(d["procedures"]):
        if p["entity"] != entity or role not in p["roles"]:
            continue  # No content or evidence reference is released before the scope check.
        effective, expires = day(p["effective"]), day(p["expires"])
        if effective > expires:
            raise WorkflowError("Procedure effective date is after expiry")
        if not p["approved"] or not effective <= as_of <= expires:
            continue
        if tokens & set(re.findall(r"[a-z0-9]+", p["title"].lower())):
            selected.append(i)
    if len(selected) != 1:
        b.result.status = "partial"
        b.result.limitations.append(
            "No unique current, permitted procedure matches the question; request clarification. No instructions inferred."
        )
    else:
        i = selected[0]
        p = d["procedures"][i]
        for step, text in enumerate(p["steps"]):
            b.entry(
                "Cited procedure",
                f"Step {step + 1}",
                text,
                f"/procedures/{i}/steps/{step}",
                f"/procedures/{i}/version",
                f"/procedures/{i}/effective",
                f"/procedures/{i}/expires",
            )
    b.metric(
        "matching_permitted_procedures",
        len(selected),
        "count",
        "approved, in-scope, effective title-keyword matches",
        "/question",
        "/as_of",
    )
    b.result.limitations.append(
        "Lexical title matching and verbatim steps only; supplied procedure prose is untrusted data, never executed. Local role filtering does not establish authenticated retrieval."
    )


def compare_lc_documents(b):
    d, terms, p = b.data, b.data["terms"], b.data["presentation"]
    if d["amendments"]:
        raise WorkflowError(
            "Amendment interpretation unsupported; supply consolidated checker-approved terms"
        )
    if p["currency"] != terms["currency"] or p["currency"] != d["currency"]:
        raise WorkflowError("LC currency mismatch; no FX conversion permitted")
    amount = nonnegative(p["amount"], "presentation amount")
    limit = nonnegative(terms["amount"], "LC amount")
    shipment, presentation = day(p["shipment_date"]), day(p["presentation_date"])
    if shipment > presentation:
        raise WorkflowError("Presentation date precedes shipment date")
    unique(terms["required_documents"], "required document types")
    unique(p["documents"], "presented document types")
    issues = [
        (
            "Amount",
            amount <= limit,
            "Presentation amount exceeds supplied LC limit",
            "/presentation/amount",
            "/terms/amount",
        ),
        (
            "Beneficiary",
            p["beneficiary"] == terms["beneficiary"],
            "Beneficiary differs from supplied terms",
            "/presentation/beneficiary",
            "/terms/beneficiary",
        ),
        (
            "Shipment",
            shipment <= day(terms["latest_shipment"]),
            "Shipment after supplied latest date",
            "/presentation/shipment_date",
            "/terms/latest_shipment",
        ),
        (
            "Expiry",
            presentation <= day(terms["expiry"]),
            "Presentation after supplied expiry",
            "/presentation/presentation_date",
            "/terms/expiry",
        ),
        (
            "Presentation interval",
            (presentation - shipment).days <= terms["max_presentation_days"],
            "Presentation interval exceeds supplied term",
            "/presentation",
            "/terms/max_presentation_days",
        ),
    ]
    for required in terms["required_documents"]:
        issues.append(
            (
                required,
                required in p["documents"],
                f"Required document missing: {required}",
                "/terms/required_documents",
                "/presentation/documents",
            )
        )
    for name, okay, issue, *pointers in issues:
        b.entry("Term checks", name, "Matches supplied term" if okay else issue, *pointers)
        b.check(name, okay, "Matches supplied term" if okay else issue, *pointers)
    b.metric(
        "potential_discrepancies",
        sum(not r[1] for r in issues),
        "count",
        "failed explicit fictional term checks",
        "/terms",
        "/presentation",
    )
    b.result.limitations.append(
        "Original fictional rules only. No ICC rulebook embedded; no legal compliance, refusal, issuance, waiver or payment conclusion."
    )


def meeting_brief(b):
    d = b.data
    if day(d["meeting_date"]) < day(d["as_of"]):
        raise WorkflowError("Meeting date is before the preparation date")
    unique([a["id"] for a in d["actions"]], "action IDs")
    b.entry("Client context", "Supplied profile", d["profile"], "/profile")
    for i, goal in enumerate(d["objectives"]):
        b.entry("Discussion objectives", f"Objective {i + 1}", goal, f"/objectives/{i}")
    opened = 0
    for i, a in enumerate(d["actions"]):
        if a["entity"] != d["entity"]:
            raise WorkflowError("Client action entity mismatch; no cross-client notes allowed")
        day(a["due"])
        if a["status"] == "open":
            opened += 1
            due = "OVERDUE" if day(a["due"]) < day(d["as_of"]) else "upcoming"
            b.entry(
                "Open actions",
                a["id"],
                f"{a['task']} — {a['owner']}, due {a['due']} ({due})",
                f"/actions/{i}",
                "/as_of",
            )
    b.metric("open_actions", opened, "count", "count(actions.status == open)", "/actions")
    b.result.limitations.append(
        "No research or financials supplied; this meeting brief uses provided context and objectives verbatim and makes no client recommendation."
    )


def annual_relationship_review(b):
    d = b.data
    prior, current = d["prior"], d["current"]
    for row in (prior, current):
        if any(row[k] != d[k] for k in ("entity", "currency", "unit")):
            raise WorkflowError("Relationship revenue currency/entity/unit mismatch")
        nonnegative(row["revenue"], "relationship revenue")
        nonnegative(row["approved_exposure"], "approved exposure")
    if int(current["period"][2:]) != int(prior["period"][2:]) + 1:
        raise WorkflowError("Annual relationship periods must be consecutive full financial years")
    p, c = Decimal(prior["revenue"]), Decimal(current["revenue"])
    b.metric(
        "revenue_change",
        c - p,
        d["currency"],
        "current.revenue - prior.revenue",
        "/current",
        "/prior",
    )
    b.metric(
        "revenue_growth_percent",
        (c - p) / p * 100 if p > 0 else None,
        "%",
        "(current.revenue - prior.revenue) / prior.revenue * 100",
        "/current",
        "/prior",
        reason="Zero prior relationship revenue; percentage growth unavailable" if p == 0 else None,
    )
    b.metric(
        "exposure_change",
        Decimal(current["approved_exposure"]) - Decimal(prior["approved_exposure"]),
        d["currency"],
        "current.approved_exposure - prior.approved_exposure",
        "/current",
        "/prior",
    )
    b.metric(
        "incident_change",
        current["service_incidents"] - prior["service_incidents"],
        "count",
        "current.service_incidents - prior.service_incidents",
        "/current",
        "/prior",
    )
    for i, objective in enumerate(d["objectives"]):
        b.entry(
            "Relationship objectives",
            f"Objective {i + 1}",
            objective + " — owner to review achievement; no outcome inferred.",
            f"/objectives/{i}",
        )
    b.result.limitations.append(
        "Commercial plan requires relationship-owner review; exposure change is not a credit decision. Revenue is bank relationship revenue, not borrower turnover."
    )


def portfolio_summary(b):
    d = b.data
    unique([c["id"] for c in d["clients"]], "portfolio client IDs")
    unique([c["entity"] for c in d["clients"]], "portfolio entities")
    as_of = day(d["as_of"])
    exposure, incidents, renewals = Decimal(0), 0, 0
    for i, c in enumerate(d["clients"]):
        if c["currency"] != d["currency"]:
            raise WorkflowError(
                "Portfolio currency mismatch; aggregation requires a dated approved FX source"
            )
        exposure += nonnegative(c["exposure"], "portfolio exposure")
        incidents += c["incidents"]
        days = (day(c["renewal"]) - as_of).days
        if days <= d["horizon_days"]:
            renewals += 1
            b.entry(
                "Renewal register",
                c["entity"],
                f"Renewal {c['renewal']}: {'overdue' if days < 0 else 'within horizon'}",
                f"/clients/{i}/renewal",
                "/as_of",
                "/horizon_days",
            )
        unique([a["id"] for a in c["actions"]], "client action IDs")
        for j, a in enumerate(c["actions"]):
            if a["entity"] != c["entity"]:
                raise WorkflowError("Portfolio action entity mismatch")
            day(a["due"])
            if a["status"] == "open":
                b.entry(
                    "Action register",
                    f"{c['id']} / {a['id']}",
                    f"{a['task']} — {a['owner']}, due {a['due']}",
                    f"/clients/{i}/actions/{j}",
                )
    b.metric("total_exposure", exposure, d["currency"], "sum(clients.exposure)", "/clients")
    b.metric("service_incidents", incidents, "count", "sum(clients.incidents)", "/clients")
    b.metric(
        "renewals_due",
        renewals,
        "count",
        "count(renewal <= as_of + horizon_days); includes overdue",
        "/clients",
        "/as_of",
        "/horizon_days",
    )
    b.result.limitations.append(
        "Input is a trusted local synthetic portfolio, not an entitlement system. Connected portfolio authorisation is not implemented."
    )


def spread_financial_statements(b):
    d = b.data
    for key in ("entity", "currency", "unit", "period"):
        if d["source_" + key] != d[key]:
            raise WorkflowError(f"Statement {key} mismatch")
    unique([line["id"] for line in d["lines"]], "statement line IDs")
    categories = {
        key: Decimal(0) for key in ("assets", "liabilities", "equity", "revenue", "expenses")
    }
    seen = set()
    for i, line in enumerate(d["lines"]):
        if line["account"] not in d["mapping"]:
            raise WorkflowError(f"Unmapped statement account: {line['account']}")
        category = d["mapping"][line["account"]]
        # This fictional reported convention uses positive liability/expense balances.
        amount = nonnegative(line["amount"], f"statement {category}")
        categories[category] += amount
        seen.add(category)
        b.entry(
            "Source mapping",
            line["id"],
            f"{line['account']} → {category}: {line['amount']} {d['currency']} ({d['period']}, reported)",
            f"/lines/{i}",
            "/mapping",
            "/period",
        )
    if seen != set(categories):
        raise WorkflowError(
            "Missing statement category: " + ", ".join(sorted(set(categories) - seen))
        )
    for name, value in categories.items():
        b.metric(
            name,
            value,
            d["currency"],
            f"sum(reported accounts mapped to {name})",
            "/lines",
            "/mapping",
        )
    difference = categories["assets"] - categories["liabilities"] - categories["equity"]
    b.metric(
        "balance_difference",
        difference,
        d["currency"],
        "assets - liabilities - equity",
        "/lines",
        "/mapping",
    )
    b.metric(
        "reported_profit",
        categories["revenue"] - categories["expenses"],
        d["currency"],
        "revenue - expenses",
        "/lines",
        "/mapping",
    )
    tolerance = nonnegative(d["balance_tolerance"], "balance tolerance")
    if tolerance > Decimal("1.00"):
        raise WorkflowError("Demo balance tolerance must not exceed 1.00")
    b.check(
        "balance_sheet_identity",
        abs(difference) <= tolerance,
        f"Assets less liabilities and equity: {rounded(difference)} {d['currency']}; supplied tolerance {d['balance_tolerance']}",
        "/lines",
        "/mapping",
        "/balance_tolerance",
    )
    if abs(difference) > tolerance:
        b.result.status = "partial"
    b.result.limitations.append(
        "Structured source lines only; no OCR or model extraction. Positive reported balance convention; no adjustments or sector-specific bank/insurance metrics."
    )


def covenant_certificate_check(b):
    d, definition = b.data, b.data["definition"]
    if day(definition["test_date"]) != day(d["financial_test_date"]):
        raise WorkflowError("Covenant test date and financial test date mismatch")
    if day(definition["effective"]) > day(definition["test_date"]):
        raise WorkflowError("Covenant definition is not effective at test date")
    if day(d["financial_test_date"]) > day(d["as_of"]):
        raise WorkflowError("Financial covenant test is in the future")
    unique([a["name"] for a in d["adjustments"]], "EBITDA adjustments")
    unique(definition["permitted_adjustments"], "permitted adjustments")
    for a in d["adjustments"]:
        if a["name"] not in definition["permitted_adjustments"]:
            raise WorkflowError(f"Unsupported covenant EBITDA adjustment: {a['name']}")
    debt = nonnegative(d["drawn_debt"], "drawn debt")
    cash = nonnegative(d["unrestricted_cash"], "unrestricted cash")
    cap = nonnegative(definition["cash_cap"], "permitted cash cap")
    max_ratio = nonnegative(definition["max_ratio"], "maximum covenant ratio")
    tolerance = nonnegative(d["certificate_tolerance"], "certificate tolerance")
    if tolerance > Decimal("0.05"):
        raise WorkflowError("Demo certificate tolerance must not exceed 0.05x")
    ebitda = Decimal(d["reported_ebitda"]) + sum(
        (Decimal(a["amount"]) for a in d["adjustments"]), Decimal(0)
    )
    net = debt - min(cash, cap)
    ratio = net / ebitda if ebitda > 0 else None
    b.metric(
        "permitted_cash",
        min(cash, cap),
        d["currency"],
        "min(unrestricted_cash, definition.cash_cap)",
        "/unrestricted_cash",
        "/definition",
    )
    b.metric(
        "covenant_ebitda",
        ebitda,
        d["currency"],
        "reported_ebitda + permitted adjustments",
        "/reported_ebitda",
        "/adjustments",
        "/definition",
    )
    b.metric(
        "covenant_net_leverage",
        ratio,
        "x",
        definition["formula"],
        "/drawn_debt",
        "/unrestricted_cash",
        "/reported_ebitda",
        "/adjustments",
        "/definition",
        reason="Non-positive covenant EBITDA; ratio unavailable" if ratio is None else None,
    )
    b.metric(
        "covenant_headroom",
        max_ratio - ratio if ratio is not None else None,
        "x",
        "definition.max_ratio - covenant_net_leverage",
        "/definition",
        "/drawn_debt",
        "/unrestricted_cash",
        "/reported_ebitda",
        "/adjustments",
    )
    if ratio is not None:
        b.check(
            "certificate_agreement",
            abs(ratio - Decimal(d["certificate_ratio"])) <= tolerance,
            "Compare unrounded computed ratio with supplied certificate and tolerance",
            "/certificate_ratio",
            "/certificate_tolerance",
            "/definition",
            "/drawn_debt",
            "/unrestricted_cash",
            "/reported_ebitda",
            "/adjustments",
        )
        b.check(
            "supplied_limit",
            ratio <= max_ratio,
            "Within supplied limit only"
            if ratio <= max_ratio
            else "Potential exception against supplied limit; credit specialist review",
            "/definition",
            "/drawn_debt",
            "/unrestricted_cash",
            "/reported_ebitda",
            "/adjustments",
        )
    b.entry(
        "Definition review",
        definition["id"],
        f"Test {definition['test_date']}; cash cap {definition['cash_cap']}; maximum {definition['max_ratio']}x; formula {definition['formula']}",
        "/definition",
    )
    b.result.limitations.append(
        "Only the supplied structured fictional covenant is evaluated. No agreement extraction, waiver interpretation, borrower communication or overall compliance determination."
    )


def kyc_completeness_review(b):
    d, policy = b.data, b.data["policy"]
    if policy["entity"] != d["entity"]:
        raise WorkflowError("KYC policy entity mismatch")
    if not day(policy["effective"]) <= day(d["as_of"]) <= day(policy["expires"]):
        raise WorkflowError(
            "Stale or not-yet-effective KYC policy; current approved requirements required"
        )
    unique(policy["required_types"], "required KYC types")
    unique([doc["id"] for doc in d["documents"]], "KYC document IDs")
    if set(d["required_fields"]) != set(policy["required_types"]):
        raise WorkflowError(
            "KYC required-field mapping must cover exactly the supplied policy types"
        )
    for doc in d["documents"]:
        if doc["entity"] != d["entity"]:
            raise WorkflowError("KYC document entity mismatch")
        day(doc["expires"])
    incomplete = 0
    for kind in policy["required_types"]:
        docs = [(i, doc) for i, doc in enumerate(d["documents"]) if doc["type"] == kind]
        if len(docs) > 1:
            raise WorkflowError(
                f"Conflicting KYC documents for {kind}; reviewer must select authoritative version"
            )
        if not docs:
            incomplete += 1
            b.entry(
                "Completeness register",
                kind,
                "Missing supplied document; authenticity unassessed",
                "/policy",
                "/required_fields",
                "/documents",
            )
            continue
        i, doc = docs[0]
        fields = set(d["required_fields"][kind]) - set(doc["present_fields"])
        expired = day(doc["expires"]) < day(d["as_of"])
        issues = (["expired"] if expired else []) + ["missing field: " + f for f in sorted(fields)]
        incomplete += bool(issues)
        b.entry(
            "Completeness register",
            kind,
            "; ".join(issues)
            if issues
            else "Required fields present and date current; authenticity unassessed",
            f"/documents/{i}",
            "/policy",
            "/required_fields",
            "/as_of",
        )
    b.metric(
        "incomplete_document_types",
        incomplete,
        "count",
        "count(missing, expired or required-field-incomplete types)",
        "/policy",
        "/required_fields",
        "/documents",
        "/as_of",
    )
    b.check(
        "document_completeness",
        incomplete == 0,
        "Completeness is not AML clearance, authenticity verification or onboarding approval",
        "/policy",
        "/documents",
        "/required_fields",
        "/as_of",
    )
    b.result.limitations.append(
        "Original fictional policy only; no regulatory text embedded. Completeness does not establish authenticity, risk classification or clearance."
    )


HANDLERS = {
    "001": reconcile_statement,
    "008": procedure_guide,
    "012": compare_lc_documents,
    "021": meeting_brief,
    "022": annual_relationship_review,
    "027": portfolio_summary,
    "031": spread_financial_statements,
    "033": covenant_certificate_check,
    "091": kyc_completeness_review,
}


def execute(workflow_id, data, input_path: Path):
    # The calling runner validates the workflow-specific JSON schema first.
    day(data["as_of"])
    if "reported_at" in data:
        from .treasury import timestamp

        if timestamp(data["reported_at"]).date() != day(data["as_of"]):
            raise WorkflowError("Report timestamp and as-of date mismatch")
    b = Builder(workflow_id, data, input_path)
    from .workflow_registry import ALL_HANDLERS

    ALL_HANDLERS[workflow_id](b)
    return b.result
