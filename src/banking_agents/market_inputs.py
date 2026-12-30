"""Treasury/trading fact contracts. No implicit FX, valuation or approval semantics."""

from typing import Annotated, Literal

from pydantic import Field

from .inputs import Action, Context, Contract, Currency, Day, Money, Text

Stamp = Annotated[
    str, Field(min_length=20, max_length=40, pattern=r"T.*(?:Z|[+-][0-9]{2}:[0-9]{2})$")
]
Number = Annotated[str, Field(pattern=r"^-?[0-9]{1,12}(?:\.[0-9]{1,6})?$")]
Items = Field(min_length=1, max_length=100)


class ReportContext(Context):
    reported_at: Stamp
    prepared_by: Text
    reviewer: Text
    reference_number: Text


class Account(Contract):
    id: Text
    entity: Text
    currency: Currency
    buffer: Money | None
    undrawn_facility: Money = "0.00"


class Balance(Contract):
    id: Text
    account_id: Text
    at: Stamp
    amount: Money | None
    restricted: Money


class ExpectedFlow(Contract):
    id: Text
    account_id: Text
    at: Stamp
    amount: Money
    included_in_balance: bool


class Liquidity(ReportContext):
    aggregation_rule: Literal["account-only"]
    cutoff: Stamp
    max_balance_age_seconds: Annotated[int, Field(ge=0, le=86400)]
    accounts: Annotated[list[Account], Items]
    balances: Annotated[list[Balance], Field(max_length=100)]
    flows: Annotated[list[ExpectedFlow], Field(max_length=200)]


class CashRecord(Contract):
    id: Text
    entity: Text
    currency: Currency
    date: Day
    amount: Money
    owner: Text
    source_ref: Text


class CashMapping(Contract):
    forecast_id: Text
    actual_id: Text


class ForecastVariance(ReportContext):
    forecast_version: Text
    period_start: Day
    period_end: Day
    complete_through: Day
    forecast: Annotated[list[CashRecord], Items]
    actual: Annotated[list[CashRecord], Field(max_length=100)]
    approved_mapping: Annotated[list[CashMapping], Field(max_length=100)]


class Exposure(Contract):
    id: Text
    entity: Text
    currency: Currency
    bucket: Text
    instrument: Literal["cash-flow"]
    amount: Money


class ExposureScope(Contract):
    entity: Text
    currency: Currency
    bucket: Text


class FXRate(Contract):
    currency: Currency
    at: Stamp
    reporting_per_unit: Number
    source_ref: Text


class Scenario(Contract):
    name: Text
    rate_shock_fraction: Number


class FXExposure(ReportContext):
    model: Literal["linear-cash-flow"]
    quotation: Literal["reporting-currency-per-exposure-unit"]
    aggregation_rule: Literal["sum-within-permitted-entity-currency-bucket"]
    permitted_scopes: Annotated[list[ExposureScope], Items]
    exposures: Annotated[list[Exposure], Items]
    rates: Annotated[list[FXRate], Items]
    max_rate_age_seconds: Annotated[int, Field(ge=0, le=86400)]
    scenarios: Annotated[list[Scenario], Field(min_length=1, max_length=10)]


class Snapshot(Contract):
    id: Text
    section: Literal["liquidity", "funding", "risk", "scenario", "pnl"]
    entity: Text
    currency: Currency
    unit: Literal["ones"]
    period: Text
    as_of: Day
    value: Money | None
    definition: Text
    source_run: Text
    source_ref: Text


class CommitteeReport(ReportContext):
    period: Text
    snapshots: Annotated[list[Snapshot], Field(max_length=50)]
    decisions_for_review: Annotated[list[Text], Field(min_length=1, max_length=20)]
    actions: Annotated[list[Action], Field(max_length=50)]


class PnLComponent(Contract):
    id: Text
    category: Literal["trading", "fees", "other"]
    entity: Text
    desk: Text
    currency: Currency
    valuation_date: Day
    amount: Money
    note: Text
    source_ref: Text


class DeskPnL(ReportContext):
    desk: Text
    valuation_date: Day
    sign_definition: Literal["positive-is-profit"]
    reported_pnl: Money
    reported_source_ref: Text
    residual_tolerance: Money
    components: Annotated[list[PnLComponent], Items]


class TradeRecord(Contract):
    record_id: Text
    trade_id: Text
    revision: Annotated[int, Field(ge=1, le=1000)]
    state: Literal["active", "cancelled"]
    entity: Text
    desk: Text
    instrument: Text
    side: Literal["buy", "sell"]
    quantity: Number | None
    price: Number | None
    currency: Currency
    trade_date: Day
    settlement_date: Day


class TradeBlotter(ReportContext):
    desk: Text
    lifecycle_rule: Literal["highest-revision-wins-cancellation-removes"]
    field_mapping: dict[Text, Text]
    quantity_tolerance: Number
    price_tolerance: Number
    left: Annotated[list[TradeRecord], Items]
    right: Annotated[list[TradeRecord], Items]


class Fill(Contract):
    id: Text
    quantity: Number
    price: Number
    at: Stamp


class ExecutionOrder(Contract):
    id: Text
    entity: Text
    desk: Text
    instrument: Literal["cash-equity"]
    multiplier: Literal["1"]
    side: Literal["buy", "sell"]
    currency: Currency
    order_quantity: Number | None
    benchmark_price: Number
    benchmark_definition: Text
    benchmark_at: Stamp
    fees: Money
    fee_currency: Currency
    fills: Annotated[list[Fill], Items]


class ExecutionComparison(ReportContext):
    desk: Text
    max_benchmark_age_seconds: Annotated[int, Field(ge=0, le=86400)]
    orders: Annotated[list[ExecutionOrder], Field(min_length=1, max_length=30)]


class Observation(Contract):
    id: Text
    topic: Text
    observed_value: Text
    at: Stamp
    source_ref: Text
    commentary: Text | None


class CalendarEvent(Contract):
    id: Text
    name: Text
    at: Stamp
    time_zone: Text
    source_ref: Text


class DeskBrief(ReportContext):
    desk: Text
    period: Text
    max_observation_age_seconds: Annotated[int, Field(ge=0, le=86400)]
    observations: Annotated[list[Observation], Field(max_length=100)]
    events: Annotated[list[CalendarEvent], Field(max_length=30)]
    snapshots: Annotated[list[Snapshot], Field(max_length=30)]
    actions: Annotated[list[Action], Field(max_length=50)]


MARKET_INPUTS = {
    "081": Liquidity,
    "082": ForecastVariance,
    "085": FXExposure,
    "090": CommitteeReport,
    "101": DeskPnL,
    "102": TradeBlotter,
    "103": ExecutionComparison,
    "104": DeskBrief,
}
