"""Desk support only: reconciliation and supplied-benchmark comparison, never execution."""

from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from .common import WorkflowError
from .treasury import exception, report_actions, report_snapshots, same_scope, timestamp
from .workflows import day, nonnegative, unique


def desk_pnl(b):
    d = b.data
    if d["valuation_date"] != d["as_of"]:
        raise WorkflowError("P&L valuation/report date mismatch")
    unique([r["id"] for r in d["components"]], "P&L component IDs")
    tolerance = nonnegative(d["residual_tolerance"], "residual tolerance")
    total = fees = Decimal(0)
    table = b.table(
        "PnL bridge", ["Component", "Category", "Amount", "Supplied commentary", "Source"], [2]
    )
    for i, r in enumerate(d["components"]):
        same_scope(r, d, ("entity", "desk", "currency", "valuation_date"))
        total += Decimal(r["amount"])
        if r["category"] == "fees":
            fees += Decimal(r["amount"])
        b.row(
            table,
            [r["id"], r["category"], r["amount"], r["note"], r["source_ref"]],
            [f"/components/{i}"],
        )
        b.entry(
            "Approved components",
            r["id"],
            f"{r['amount']} {d['currency']}; supplied note: {r['note']} [{r['source_ref']}]",
            f"/components/{i}",
        )
    reported = Decimal(d["reported_pnl"])
    residual = reported - total
    for name, value, formula, pointers in [
        (
            "reported_pnl",
            reported,
            "supplied reported desk P&L",
            ["/reported_pnl", "/reported_source_ref"],
        ),
        ("component_sum", total, "sum signed approved components", ["/components"]),
        ("fees", fees, "sum components with category fees; signed P&L convention", ["/components"]),
        (
            "unexplained_residual",
            residual,
            "reported P&L - component sum",
            ["/reported_pnl", "/components"],
        ),
    ]:
        b.metric(name, value, d["currency"], formula, *pointers)
    b.check(
        "residual_tolerance",
        abs(residual) <= tolerance,
        "Absolute unexplained residual compared with supplied tolerance; no cause inferred",
        "/reported_pnl",
        "/components",
        "/residual_tolerance",
    )
    b.entry(
        "Residual review",
        "Unexplained",
        f"Residual {residual}; supplied tolerance {tolerance}; reviewer investigates; no valuation attribution invented",
        "/reported_pnl",
        "/components",
        "/residual_tolerance",
    )
    b.result.limitations.append(
        "Reconciles supplied approved components only; no independent book valuation, Greek attribution or trade booking."
    )


def trade_blotter(b):
    d = b.data
    fields = {
        "instrument",
        "side",
        "quantity",
        "price",
        "currency",
        "trade_date",
        "settlement_date",
        "revision",
    }
    if d["field_mapping"] != {key: key for key in sorted(fields)}:
        raise WorkflowError(
            "Unsupported field mapping; normalise exports to the explicitly mapped contract"
        )
    qt = nonnegative(d["quantity_tolerance"], "quantity tolerance")
    pt = nonnegative(d["price_tolerance"], "price tolerance")
    table = b.table(
        "Reconciliation",
        ["Trade ID", "Classification", "Left record", "Right record", "Detail"],
        [],
    )
    selected = []
    duplicated = set()
    for side in ("left", "right"):
        unique([r["record_id"] for r in d[side]], side + " record IDs")
        grouped = defaultdict(list)
        for i, r in enumerate(d[side]):
            same_scope(r, d, ("entity", "currency", "desk"))
            day(r["trade_date"])
            day(r["settlement_date"])
            grouped[r["trade_id"]].append((i, r))
        current = {}
        for trade, rows in grouped.items():
            revisions = [r["revision"] for _, r in rows]
            if len(set(revisions)) != len(revisions):
                duplicated.add(trade)
                pointers = [f"/{side}/{i}" for i, _ in rows]
                b.entry(
                    "Exceptions",
                    trade,
                    "Unresolved duplicate revision; no winner selected",
                    *pointers,
                )
                b.row(
                    table,
                    [trade, "unresolved duplicate", side, "—", "Duplicate revision source records"],
                    pointers,
                )
                exception(b, "Unresolved duplicate revisions: " + trade, "/left", "/right")
            else:
                current[trade] = max(rows, key=lambda pair: pair[1]["revision"])
        selected.append(current)
    left, right = selected
    counts = {
        "exact_matches": 0,
        "field_mismatches": 0,
        "unmatched_records": 0,
        "cancelled_both": 0,
        "unresolved_duplicates": len(duplicated),
    }
    for trade in sorted((set(left) | set(right)) - duplicated):
        left_record, r = left.get(trade), right.get(trade)
        pointers = (
            ([f"/left/{left_record[0]}"] if left_record else [])
            + ([f"/right/{r[0]}"] if r else [])
            + ["/lifecycle_rule", "/field_mapping"]
        )
        if not left_record or not r:
            category = "unmatched_records"
            detail = "Stable key absent from one export; no fuzzy match substituted"
        elif left_record[1]["state"] == r[1]["state"] == "cancelled":
            category = "cancelled_both"
            detail = "Highest revisions cancelled on both exports; excluded from active matching"
        else:
            changes = []
            for field in sorted(fields | {"state"}):
                lv, rv = left_record[1][field], r[1][field]
                if field in ("quantity", "price"):
                    if lv is None or rv is None:
                        changes.append(field + " absent; zero is not substituted")
                    elif abs(Decimal(lv) - Decimal(rv)) > (qt if field == "quantity" else pt):
                        changes.append(field + " outside tolerance")
                elif lv != rv:
                    changes.append(field + " mismatch")
            category = "field_mismatches" if changes else "exact_matches"
            detail = (
                "; ".join(changes)
                if changes
                else "Selected stable trade/revision keys and all mapped fields agree within supplied tolerances"
            )
        counts[category] += 1
        b.entry("Reconciliation", trade, category + ": " + detail, *pointers)
        b.row(
            table,
            [
                trade,
                category,
                left_record[1]["record_id"] if left_record else None,
                r[1]["record_id"] if r else None,
                detail,
            ],
            pointers,
        )
    for key, value in counts.items():
        b.metric(
            key,
            value,
            "count",
            "explicit stable trade IDs; highest-revision lifecycle rule",
            "/left",
            "/right",
            "/lifecycle_rule",
            "/quantity_tolerance",
            "/price_tolerance",
        )
    b.result.limitations.append(
        "Snapshot lifecycle: highest integer revision wins, cancelled highest revision removes the active trade. Duplicate revisions remain unresolved. No fuzzy matching, booking, settlement or valuation."
    )


def execution_comparison(b):
    d = b.data
    unique([o["id"] for o in d["orders"]], "order IDs")
    unique([f["id"] for o in d["orders"] for f in o["fills"]], "fill IDs")
    total_cost = total_fees = benchmark_notional = Decimal(0)
    table = b.table(
        "Execution",
        [
            "Order",
            "Side",
            "Executed quantity",
            "Execution VWAP",
            "Benchmark",
            "Adverse bps",
            "Adverse amount",
            "Fees",
            "All-in cost",
            "Fill rate percent",
        ],
        [2, 3, 4, 5, 6, 7, 8, 9],
    )
    fills_table = b.table("Fills", ["Order", "Fill", "Quantity", "Price", "Notional"], [2, 3, 4])
    for i, o in enumerate(d["orders"]):
        same_scope(o, d, ("entity", "desk", "currency"))
        if (
            o["instrument"] != "cash-equity"
            or o["multiplier"] != "1"
            or o["fee_currency"] != d["currency"]
        ):
            raise WorkflowError("Unsupported instrument, multiplier or fee currency")
        benchmark = Decimal(o["benchmark_price"])
        if benchmark <= 0:
            raise WorkflowError("Non-positive benchmark denominator")
        qty = notional = Decimal(0)
        for j, f in enumerate(o["fills"]):
            q, p = Decimal(f["quantity"]), Decimal(f["price"])
            if q <= 0 or p <= 0:
                raise WorkflowError(
                    "Execution requires positive fill quantity and price; zero denominator unsupported"
                )
            age = (timestamp(f["at"]) - timestamp(o["benchmark_at"])).total_seconds()
            if not 0 <= age <= d["max_benchmark_age_seconds"] or timestamp(f["at"]) > timestamp(
                d["reported_at"]
            ):
                raise WorkflowError("Stale/future benchmark or future execution fill")
            qty += q
            notional += q * p
            row = len(fills_table.rows) + 2
            b.row(
                fills_table,
                [o["id"], f["id"], q, p, q * p],
                [f"/orders/{i}/fills/{j}"],
                {"4": f"=C{row}*D{row}"},
            )
        if qty <= 0:
            raise WorkflowError("Zero executed quantity denominator")
        vwap = notional / qty
        sign = Decimal(1 if o["side"] == "buy" else -1)
        bps = sign * (vwap / benchmark - 1) * 10000
        cost = sign * (vwap - benchmark) * qty
        fees = nonnegative(o["fees"], "execution fees")
        fill_rate = None
        if o["order_quantity"] is not None:
            ordered = Decimal(o["order_quantity"])
            if ordered <= 0 or qty > ordered:
                raise WorkflowError(
                    "Order quantity must be positive and not less than executed quantity"
                )
            fill_rate = qty / ordered * 100
        pointers = [f"/orders/{i}", "/max_benchmark_age_seconds"]
        for name, value, unit, formula in [
            (
                "execution_vwap",
                vwap,
                d["currency"],
                "sum(fill quantity * price) / executed quantity",
            ),
            ("adverse_bps", bps, "bps", "side_sign * (execution VWAP / benchmark - 1) * 10000"),
            (
                "adverse_amount",
                cost,
                d["currency"],
                "side_sign * (execution VWAP - benchmark) * executed quantity",
            ),
            ("fill_rate", fill_rate, "%", "executed / supplied order quantity * 100"),
        ]:
            if name == "fill_rate" and fill_rate is None:
                continue
            b.metric(o["id"] + "_" + name, value, unit, formula, *pointers)
            if name == "execution_vwap":
                b.result.metrics[-1].value = str(
                    vwap.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
                )
        total_cost += cost
        total_fees += fees
        benchmark_notional += benchmark * qty
        execution_row = len(table.rows) + 2
        fill_end = sum(len(order["fills"]) for order in d["orders"]) + 1
        calculation_formulas = {
            "2": f'=IF(COUNT(Fills!C2:C{fill_end})>0,SUMIF(Fills!A2:A{fill_end},A{execution_row},Fills!C2:C{fill_end}),"UNAVAILABLE")',
            "3": f'=IF(ISNUMBER(C{execution_row}),IF(C{execution_row}>0,SUMIF(Fills!A2:A{fill_end},A{execution_row},Fills!E2:E{fill_end})/C{execution_row},"UNAVAILABLE"),"UNAVAILABLE")',
            "5": f'=IF(COUNT(D{execution_row},E{execution_row})=2,IF(B{execution_row}="buy",1,-1)*(D{execution_row}/E{execution_row}-1)*10000,"UNAVAILABLE")',
            "6": f'=IF(COUNT(C{execution_row},D{execution_row},E{execution_row})=3,IF(B{execution_row}="buy",1,-1)*(D{execution_row}-E{execution_row})*C{execution_row},"UNAVAILABLE")',
            "8": f'=IF(COUNT(G{execution_row},H{execution_row})=2,G{execution_row}+H{execution_row},"UNAVAILABLE")',
        }
        b.row(
            table,
            [o["id"], o["side"], qty, vwap, benchmark, bps, cost, fees, cost + fees, fill_rate],
            pointers,
            calculation_formulas,
        )
        b.entry(
            "Benchmark comparison",
            o["id"],
            f"Execution VWAP {vwap.quantize(Decimal('0.000001'))}; supplied benchmark {benchmark} ({o['benchmark_definition']}, {o['benchmark_at']}); adverse {bps.quantize(Decimal('0.01'))} bps; fees {fees} separately",
            *pointers,
        )
    for name, value, unit, formula in [
        ("total_adverse_amount", total_cost, d["currency"], "sum order adverse amounts"),
        ("total_fees", total_fees, d["currency"], "sum positive execution fees"),
        (
            "all_in_adverse_cost",
            total_cost + total_fees,
            d["currency"],
            "adverse amount + separately identified fees",
        ),
        (
            "benchmark_notional_weighted_bps",
            total_cost / benchmark_notional * 10000,
            "bps",
            "sum adverse amounts / sum(benchmark price * executed quantity) * 10000",
        ),
    ]:
        b.metric(name, value, unit, formula, "/orders")
    b.result.limitations.append(
        "Positive adverse values mean worse against the supplied benchmark. This is not proven market impact, full implementation shortfall, hedge advice or best-execution certification. Unfilled opportunity cost excluded. Orders aggregate only within one currency; bps are benchmark-notional weighted. Execution VWAP is not market VWAP."
    )


def desk_brief(b):
    d = b.data
    unique([o["id"] for o in d["observations"]], "observation IDs")
    unique([e["id"] for e in d["events"]], "calendar event IDs")
    groups = defaultdict(set)
    stale = 0
    for o in d["observations"]:
        groups[(o["topic"], timestamp(o["at"]))].add(o["observed_value"])
    conflicts = {topic for (topic, _), values in groups.items() if len(values) > 1}
    table = b.table(
        "Observations",
        ["Topic", "Observed fact", "Timestamp", "Status", "Attributed commentary", "Source"],
        [],
    )
    for i, o in enumerate(d["observations"]):
        age = (timestamp(d["reported_at"]) - timestamp(o["at"])).total_seconds()
        if age < 0:
            raise WorkflowError("Market observation is future-dated")
        stale += age > d["max_observation_age_seconds"]
        state = "stale" if age > d["max_observation_age_seconds"] else "current"
        if o["topic"] in conflicts:
            state += "; conflicting source values"
        b.entry(
            "Observed facts",
            o["id"],
            f"{o['topic']}: {o['observed_value']} as at {o['at']} ({state}); source {o['source_ref']}",
            f"/observations/{i}",
        )
        if o["commentary"] is not None:
            b.entry(
                "Attributed commentary",
                o["id"],
                o["commentary"] + " — attributed to " + o["source_ref"],
                f"/observations/{i}",
            )
        b.row(
            table,
            [o["topic"], o["observed_value"], o["at"], state, o["commentary"], o["source_ref"]],
            [f"/observations/{i}"],
        )
    if stale or conflicts:
        exception(
            b,
            "Stale/conflicting market observations require reviewer resolution; no preferred source invented",
            "/observations",
        )
    for i, e in enumerate(d["events"]):
        try:
            zone = ZoneInfo(e["time_zone"])
        except ZoneInfoNotFoundError as exc:
            raise WorkflowError("Unknown event time zone") from exc
        when = timestamp(e["at"])
        if when.astimezone(zone).utcoffset() != when.utcoffset():
            raise WorkflowError("Event offset conflicts with its supplied time zone")
        b.entry(
            "Event calendar",
            e["id"],
            f"{e['name']}; {e['at']} ({e['time_zone']}); {e['source_ref']}",
            f"/events/{i}",
        )
    report_snapshots(b, {"pnl", "risk"})
    report_actions(b)
    for name, value in [
        ("observation_count", len(d["observations"])),
        ("stale_observation_count", stale),
        ("conflicting_topic_count", len(conflicts)),
    ]:
        b.metric(
            name,
            value,
            "count",
            "supplied observations and explicit freshness rule",
            "/observations",
            "/max_observation_age_seconds",
            "/reported_at",
        )
    b.result.limitations.append(
        "Supplied synthetic files only; no live news or market-data feed. Briefing preserves facts, attributed comments and unknowns. It performs no risk-limit calculation (workflow 088 remains distinct)."
    )
