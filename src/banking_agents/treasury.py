"""Original synthetic treasury rules; no external data, FX inference or funding actions."""

from datetime import datetime
from decimal import Decimal

from .common import WorkflowError
from .workflows import day, nonnegative, unique


def timestamp(value):
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if result.utcoffset() is None:
            raise ValueError("timezone required")
        return result
    except ValueError as exc:
        raise WorkflowError(f"Invalid timestamp or absent timezone: {value}") from exc


def same_scope(row, data, fields=("entity", "currency")):
    if any(row[key] != data[key] for key in fields):
        raise WorkflowError("Entity, currency, desk or period scope mismatch")


def exception(b, text, *pointers):
    """Expose partial-input exceptions in the separate checks register as well as limitations."""
    b.result.status = "partial"
    b.result.limitations.append(text)
    b.check("Reviewer resolution required", False, text, *pointers)


def liquidity_position(b):
    d = b.data
    at, cutoff = timestamp(d["reported_at"]), timestamp(d["cutoff"])
    if cutoff < at:
        raise WorkflowError("Liquidity cutoff precedes reporting timestamp")
    unique([a["id"] for a in d["accounts"]], "account IDs")
    unique([r["id"] for r in d["balances"]], "balance source IDs")
    unique([r["account_id"] for r in d["balances"]], "account balance versions")
    unique([r["id"] for r in d["flows"]], "flow IDs")
    accounts = {a["id"] for a in d["accounts"]}
    if any(r["account_id"] not in accounts for r in [*d["balances"], *d["flows"]]):
        raise WorkflowError("Unmapped balance or expected-flow account")
    table = b.table(
        "Liquidity",
        [
            "Account",
            "Entity",
            "Currency",
            "Opening available",
            "Restricted",
            "Inflows",
            "Outflows",
            "Projected",
            "Buffer",
            "Headroom",
            "Status",
        ],
        [3, 4, 5, 6, 7, 8, 9],
    )
    for i, account in enumerate(d["accounts"]):
        aid = account["id"]
        nonnegative(account["undrawn_facility"], "undrawn facility")
        buffer = (
            nonnegative(account["buffer"], "supplied buffer")
            if account["buffer"] is not None
            else None
        )
        found = [(j, r) for j, r in enumerate(d["balances"]) if r["account_id"] == aid]
        reason = None
        opening = restricted = inflow = outflow = projected = headroom = None
        pointers = [f"/accounts/{i}", "/reported_at", "/cutoff"]
        if not found or found[0][1]["amount"] is None:
            reason = f"{aid}: missing balance; projected cash unavailable"
        else:
            j, bal = found[0]
            pointers += [f"/balances/{j}"]
            age = (at - timestamp(bal["at"])).total_seconds()
            if age < 0:
                raise WorkflowError("Balance timestamp is in the future")
            if age > d["max_balance_age_seconds"]:
                reason = f"{aid}: stale balance; projected cash unavailable"
            else:
                restricted = nonnegative(bal["restricted"], "restricted cash")
                total = Decimal(bal["amount"])
                if restricted > max(total, Decimal(0)):
                    raise WorkflowError("Restricted cash exceeds positive confirmed balance")
                opening = total - restricted
                inflow = outflow = Decimal(0)
                for k, flow in enumerate(d["flows"]):
                    if flow["account_id"] != aid:
                        continue
                    when = timestamp(flow["at"])
                    pointers.append(f"/flows/{k}")
                    # Balance contains all earlier flows; explicit inclusion also wins.
                    if when <= timestamp(bal["at"]) or flow["included_in_balance"] or when > cutoff:
                        b.entry(
                            "Exceptions",
                            flow["id"],
                            "Excluded: before/in balance or beyond cutoff; never counted twice",
                            f"/flows/{k}",
                            f"/balances/{j}",
                            "/cutoff",
                        )
                        continue
                    amount = Decimal(flow["amount"])
                    inflow += max(amount, Decimal(0))
                    outflow += max(-amount, Decimal(0))
                projected = opening + inflow - outflow
                headroom = projected - buffer if buffer is not None else None
        if reason:
            exception(b, reason, *pointers)
        for name, value in [
            ("opening_available", opening),
            ("restricted_cash", restricted),
            ("inflows", inflow),
            ("outflows", outflow),
            ("projected_cash", projected),
            ("buffer_headroom", headroom),
        ]:
            b.metric(
                f"{aid}_{name}",
                value,
                account["currency"],
                "opening available + subsequent inflows - subsequent outflows; restricted and undrawn facilities excluded"
                if name == "projected_cash"
                else name,
                *pointers,
                reason=reason if value is None and name == "projected_cash" else None,
            )
        b.entry(
            "Liquidity position",
            aid,
            f"Entity {account['entity']}; currency {account['currency']}; projected {projected if projected is not None else 'UNAVAILABLE'}; restricted {restricted if restricted is not None else 'UNAVAILABLE'}; buffer {buffer if buffer is not None else 'not supplied'}",
            *pointers,
        )
        if headroom is not None:
            b.check(
                aid + "_buffer",
                headroom >= 0,
                "Compare only with supplied internal buffer",
                *pointers,
            )
        row = len(table.rows) + 2
        b.row(
            table,
            [
                aid,
                account["entity"],
                account["currency"],
                opening,
                restricted,
                inflow,
                outflow,
                projected,
                buffer,
                headroom,
                reason or "Draft; human review",
            ],
            pointers,
            {
                "7": f'=IF(COUNT(D{row},F{row},G{row})=3,D{row}+F{row}-G{row},"UNAVAILABLE")',
                "9": f'=IF(COUNT(H{row},I{row})=2,H{row}-I{row},"UNAVAILABLE")',
            },
        )
    b.result.limitations.append(
        "Account-only model: no cross-entity/currency consolidation, funding execution or facility availability inference. Opening means available cash at each supplied balance timestamp."
    )


def forecast_variance(b):
    d = b.data
    start, end, covered = day(d["period_start"]), day(d["period_end"]), day(d["complete_through"])
    if not start <= covered <= end or covered > day(d["as_of"]):
        raise WorkflowError("Invalid forecast period or reporting completeness date")
    for side in ("forecast", "actual"):
        unique([r["id"] for r in d[side]], side + " IDs")
        for r in d[side]:
            same_scope(r, d)
            if side == "actual" and day(r["date"]) > day(d["as_of"]):
                raise WorkflowError("Actual cash record is future-dated")
    unique([m["forecast_id"] for m in d["approved_mapping"]], "forecast mappings")
    unique([m["actual_id"] for m in d["approved_mapping"]], "actual mappings")
    f = {r["id"]: (i, r) for i, r in enumerate(d["forecast"])}
    a = {r["id"]: (i, r) for i, r in enumerate(d["actual"])}
    table = b.table(
        "Variance",
        [
            "Forecast ID",
            "Actual ID",
            "Forecast",
            "Actual",
            "Signed variance",
            "Classification",
            "Owner",
            "Dates / version",
        ],
        [2, 3, 4],
    )
    usedf, useda = set(), set()
    for m in d["approved_mapping"]:
        if m["forecast_id"] not in f or m["actual_id"] not in a:
            raise WorkflowError("Approved mapping refers to an absent source record")
        i, fr = f[m["forecast_id"]]
        j, ar = a[m["actual_id"]]
        usedf.add(fr["id"])
        useda.add(ar["id"])
        delta = Decimal(ar["amount"]) - Decimal(fr["amount"])
        timing = fr["date"] != ar["date"]
        classification = (
            "amount-and-timing"
            if delta and timing
            else "amount"
            if delta
            else "timing"
            if timing
            else "matched"
        )
        pointers = [f"/forecast/{i}", f"/actual/{j}", "/approved_mapping", "/forecast_version"]
        b.entry(
            "Variance investigation",
            fr["id"],
            f"{classification}; actual minus forecast = {delta}; dates {fr['date']} / {ar['date']}; owner {fr['owner']}. No business cause inferred.",
            *pointers,
        )
        row = len(table.rows) + 2
        b.row(
            table,
            [
                fr["id"],
                ar["id"],
                fr["amount"],
                ar["amount"],
                delta,
                classification,
                fr["owner"],
                f"{fr['date']} / {ar['date']} / {d['forecast_version']}",
            ],
            pointers,
            {"4": f"=D{row}-C{row}"},
        )
    for side, records, used in [("forecast", d["forecast"], usedf), ("actual", d["actual"], useda)]:
        for i, r in enumerate(records):
            if r["id"] not in used:
                b.entry(
                    "Unmatched items",
                    r["id"],
                    f"Unmatched {side}; follow-up owner {r['owner']}; cause unavailable",
                    f"/{side}/{i}",
                )
                b.row(
                    table,
                    [
                        r["id"] if side == "forecast" else "UNMATCHED",
                        r["id"] if side == "actual" else "UNMATCHED",
                        r["amount"] if side == "forecast" else None,
                        r["amount"] if side == "actual" else None,
                        None,
                        "unmatched",
                        r["owner"],
                        r["date"],
                    ],
                    [f"/{side}/{i}"],
                )
    forecast = sum(
        (Decimal(r["amount"]) for r in d["forecast"] if start <= day(r["date"]) <= end), Decimal(0)
    )
    actual = sum(
        (Decimal(r["amount"]) for r in d["actual"] if start <= day(r["date"]) <= covered),
        Decimal(0),
    )
    b.metric(
        "period_forecast",
        forecast,
        d["currency"],
        "sum signed full-period forecast",
        "/forecast",
        "/period_start",
        "/period_end",
        "/forecast_version",
    )
    b.metric(
        "reported_actual",
        actual,
        d["currency"],
        "sum signed actual through complete_through",
        "/actual",
        "/period_start",
        "/complete_through",
    )
    b.metric(
        "period_variance",
        actual - forecast if covered == end else None,
        d["currency"],
        "actual - forecast; unavailable until full period is complete",
        "/forecast",
        "/actual",
        "/complete_through",
        "/period_end",
        reason="Incomplete reporting period; full-period variance unavailable"
        if covered != end
        else None,
    )
    b.result.limitations.append(
        "Signed differences are not automatically favourable. Timing attribution uses only mapped IDs and supplied dates; no economic cause is inferred."
    )


def fx_scenarios(b):
    d = b.data
    at = timestamp(d["reported_at"])

    def key(r):
        return (r["entity"], r["currency"], r["bucket"])

    unique([key(r) for r in d["permitted_scopes"]], "FX scopes")
    unique([r["id"] for r in d["exposures"]], "exposure IDs")
    unique([r["currency"] for r in d["rates"]], "rate currency versions")
    unique([r["name"] for r in d["scenarios"]], "scenario names")
    scopes = {key(r) for r in d["permitted_scopes"]}
    if scopes - {key(r) for r in d["exposures"]}:
        raise WorkflowError("Missing exposure records for a reported scope; zero is not inferred")
    if any(key(r) not in scopes or r["instrument"] != "cash-flow" for r in d["exposures"]):
        raise WorkflowError(
            "Unsupported instrument or non-permitted FX scope; notionals are not economic exposure"
        )
    rates = {r["currency"]: (i, r) for i, r in enumerate(d["rates"])}
    table = b.table(
        "FX scenarios",
        [
            "Entity",
            "Bucket",
            "Exposure currency",
            "Gross positive",
            "Gross negative",
            "Net",
            "Rate",
            "Base translation",
            "Scenario",
            "Rate shock fraction",
            "Shocked translation",
            "Change",
        ],
        [3, 4, 5, 6, 7, 9, 10, 11],
    )
    for gi, scope in enumerate(d["permitted_scopes"], 1):
        currency = scope["currency"]
        if currency not in rates:
            raise WorkflowError("Missing explicit FX rate for " + currency)
        ri, rate = rates[currency]
        age = (at - timestamp(rate["at"])).total_seconds()
        if not 0 <= age <= d["max_rate_age_seconds"] or Decimal(rate["reporting_per_unit"]) <= 0:
            raise WorkflowError("Stale/future/non-positive FX rate")
        pos = neg = Decimal(0)
        pointers = [f"/permitted_scopes/{gi - 1}", f"/rates/{ri}", "/quotation"]
        for i, e in enumerate(d["exposures"]):
            if key(e) == key(scope):
                value = Decimal(e["amount"])
                pos += max(value, Decimal(0))
                neg += min(value, Decimal(0))
                pointers.append(f"/exposures/{i}")
        net = pos + neg
        base = net * Decimal(rate["reporting_per_unit"])
        for name, value, unit in [
            ("gross_positive", pos, currency),
            ("gross_negative", neg, currency),
            ("net", net, currency),
            ("base_translation", base, d["currency"]),
        ]:
            b.metric(
                f"group_{gi}_{name}",
                value,
                unit,
                "linear signed cash-flow exposure; reporting currency units per exposure unit",
                *pointers,
            )
        for si, scenario in enumerate(d["scenarios"], 1):
            shock = Decimal(scenario["rate_shock_fraction"])
            if shock <= -1:
                raise WorkflowError("FX rate shock must leave a positive rate")
            translated = base * (1 + shock)
            for name, value in [("translation", translated), ("change", translated - base)]:
                b.metric(
                    f"group_{gi}_scenario_{si}_{name}",
                    value,
                    d["currency"],
                    "net exposure * supplied rate * (1 + supplied shock)"
                    if name == "translation"
                    else "shocked translation - base translation",
                    *pointers,
                    f"/scenarios/{si - 1}",
                )
            row = len(table.rows) + 2
            b.row(
                table,
                [
                    scope["entity"],
                    scope["bucket"],
                    currency,
                    pos,
                    neg,
                    net,
                    rate["reporting_per_unit"],
                    base,
                    scenario["name"],
                    shock,
                    translated,
                    translated - base,
                ],
                pointers + [f"/scenarios/{si - 1}"],
                {
                    "5": f"=D{row}+E{row}",
                    "7": f"=F{row}*G{row}",
                    "10": f"=H{row}*(1+J{row})",
                    "11": f"=K{row}-H{row}",
                },
            )
            b.entry(
                "Scenarios",
                scenario["name"],
                f"{scope['entity']} / {scope['bucket']} / {currency}: base {base}; translated {translated}; change {translated - base} {d['currency']}; supplied shock {shock}",
                *pointers,
                f"/scenarios/{si - 1}",
            )
    b.result.limitations.append(
        "Linear cash-flow scenario translation, not a forecast, derivative valuation or hedge recommendation. Gross signs shown before permitted within-scope consolidation; no cross-scope netting."
    )


def report_snapshots(b, allowed_sections):
    d = b.data
    unique([r["id"] for r in d["snapshots"]], "snapshot IDs")
    found = set()
    table = b.table(
        "Snapshots",
        [
            "ID",
            "Section",
            "Value",
            "Currency / units",
            "Date / period",
            "Definition",
            "Source run / locator",
        ],
        [2],
    )
    for i, r in enumerate(d["snapshots"]):
        same_scope(r, d)
        if (
            r["section"] not in allowed_sections
            or r["period"] != d["period"]
            or r["as_of"] != d["as_of"]
        ):
            raise WorkflowError("Incompatible snapshot section, period or date")
        found.add(r["section"])
        b.metric(
            "snapshot_" + r["id"],
            r["value"],
            r["currency"],
            r["definition"],
            f"/snapshots/{i}",
            reason=f"{r['id']}: supplied snapshot unavailable" if r["value"] is None else None,
        )
        category = {"scenario": "Scenarios", "pnl": "Approved P&L"}.get(
            r["section"], r["section"].title()
        )
        b.entry(
            category,
            r["id"],
            f"{r['value'] if r['value'] is not None else 'UNAVAILABLE'} {r['currency']} {r['unit']}; {r['definition']}; source run {r['source_run']} at {r['source_ref']}",
            f"/snapshots/{i}",
        )
        b.row(
            table,
            [
                r["id"],
                r["section"],
                r["value"],
                f"{r['currency']} / {r['unit']}",
                r["as_of"] + " / " + r["period"],
                r["definition"],
                r["source_run"] + " / " + r["source_ref"],
            ],
            [f"/snapshots/{i}"],
        )
    for section in allowed_sections - found:
        category = {"scenario": "Scenarios", "pnl": "Approved P&L"}.get(section, section.title())
        b.entry(
            category,
            "Unavailable",
            "No validated snapshot supplied; no metric invented",
            "/snapshots",
        )
        exception(b, "Unavailable section: " + section, "/snapshots")


def report_actions(b):
    d = b.data
    unique([a["id"] for a in d["actions"]], "action IDs")
    for i, a in enumerate(d["actions"]):
        same_scope(a, d, ("entity",))
        day(a["due"])
        b.entry(
            "Actions",
            a["id"],
            f"{a['task']}; owner {a['owner']}; due {a['due']}; {a['status']}",
            f"/actions/{i}",
        )


def treasury_committee(b):
    report_snapshots(b, {"liquidity", "funding", "risk", "scenario"})
    b.entry(
        "Executive summary",
        "Scope",
        f"{b.data['entity']} / {b.data['period']} / {b.data['currency']}; supplied snapshots only; decisions pending reviewer",
        "/entity",
        "/period",
        "/currency",
        "/snapshots",
    )
    for i, text in enumerate(b.data["decisions_for_review"]):
        b.entry("Decisions for review", f"Review {i + 1}", text, f"/decisions_for_review/{i}")
    b.entry(
        "Exceptions",
        "Review status",
        "All sections remain drafts; no funding, investment or risk decision executed",
        "/reviewer",
    )
    report_actions(b)
