"""Distinct input contracts for P0 reference demonstrations; JSON strings preserve decimals."""

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


Text = Annotated[str, Field(min_length=1, max_length=500)]
Money = Annotated[str, Field(pattern=r"^-?[0-9]{1,13}(?:\.[0-9]{1,2})?$")]
Currency = Annotated[str, Field(pattern=r"^[A-Z]{3}$")]
Day = Annotated[str, Field(pattern=r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")]
Year = Annotated[str, Field(pattern=r"^FY[0-9]{4}$")]


class Context(Contract):
    synthetic: Literal[True]
    entity: Text
    as_of: Day
    currency: Currency
    unit: Literal["ones"]


class Transaction(Contract):
    id: Text
    reference: Text
    account: Text
    amount: Money
    currency: Currency
    date: Day


class Reconciliation(Context):
    account: Text
    sign_convention: Literal["credits-positive"]
    tolerance: Money
    max_days: Annotated[int, Field(ge=0, le=5)]
    bank: Annotated[list[Transaction], Field(min_length=1, max_length=100)]
    ledger: Annotated[list[Transaction], Field(min_length=1, max_length=100)]


class Procedure(Contract):
    id: Text
    entity: Text
    title: Text
    version: Text
    effective: Day
    expires: Day
    approved: bool
    roles: Annotated[list[Text], Field(min_length=1, max_length=10)]
    steps: Annotated[list[Text], Field(min_length=1, max_length=20)]


class SOP(Context):
    question: Text
    procedures: Annotated[list[Procedure], Field(min_length=1, max_length=50)]


class LCTerms(Contract):
    id: Text
    beneficiary: Text
    amount: Money
    currency: Currency
    latest_shipment: Day
    expiry: Day
    max_presentation_days: Annotated[int, Field(ge=0, le=90)]
    required_documents: Annotated[list[Text], Field(min_length=1, max_length=20)]


class Presentation(Contract):
    id: Text
    beneficiary: Text
    amount: Money
    currency: Currency
    shipment_date: Day
    presentation_date: Day
    documents: Annotated[list[Text], Field(max_length=20)]


class LC(Context):
    rule_set: Literal["fictional-explicit-terms-v1"]
    terms: LCTerms
    presentation: Presentation
    amendments: Annotated[list[Text], Field(max_length=10)]


class Action(Contract):
    id: Text
    entity: Text
    task: Text
    owner: Text
    due: Day
    status: Literal["open", "closed"]


class ClientMeeting(Context):
    profile: Text
    meeting_date: Day
    objectives: Annotated[list[Text], Field(min_length=1, max_length=10)]
    actions: Annotated[list[Action], Field(max_length=50)]


class AnnualPeriod(Contract):
    entity: Text
    period: Year
    currency: Currency
    unit: Literal["ones"]
    revenue: Money
    approved_exposure: Money
    service_incidents: Annotated[int, Field(ge=0, le=100000)]


class AnnualReview(Context):
    prior: AnnualPeriod
    current: AnnualPeriod
    objectives: Annotated[list[Text], Field(min_length=1, max_length=10)]


class PortfolioClient(Contract):
    id: Text
    entity: Text
    currency: Currency
    exposure: Money
    renewal: Day
    incidents: Annotated[int, Field(ge=0, le=100000)]
    actions: Annotated[list[Action], Field(max_length=20)]


class Portfolio(Context):
    horizon_days: Annotated[int, Field(ge=1, le=90)]
    clients: Annotated[list[PortfolioClient], Field(min_length=1, max_length=50)]


class StatementLine(Contract):
    id: Text
    account: Text
    amount: Money


class Spread(Context):
    period: Year
    source_entity: Text
    source_currency: Currency
    source_unit: Literal["ones"]
    source_period: Year
    accounting_basis: Literal["synthetic-reported-no-adjustments"]
    # Approved mapping may map multiple original accounts into one category.
    mapping: dict[Text, Literal["assets", "liabilities", "equity", "revenue", "expenses"]]
    lines: Annotated[list[StatementLine], Field(min_length=1, max_length=100)]
    balance_tolerance: Money


class CovenantDefinition(Contract):
    id: Text
    effective: Day
    test_date: Day
    formula: Literal["(drawn_debt - permitted_cash) / covenant_ebitda"]
    max_ratio: Money
    cash_cap: Money
    permitted_adjustments: Annotated[list[Text], Field(max_length=10)]


class Adjustment(Contract):
    name: Text
    amount: Money


class Covenant(Context):
    definition: CovenantDefinition
    financial_test_date: Day
    drawn_debt: Money
    unrestricted_cash: Money
    reported_ebitda: Money
    adjustments: Annotated[list[Adjustment], Field(max_length=10)]
    certificate_ratio: Money
    certificate_tolerance: Money


class KYCPolicy(Contract):
    id: Text
    version: Text
    entity: Text
    effective: Day
    expires: Day
    required_types: Annotated[list[Text], Field(min_length=1, max_length=20)]


class KYCDocument(Contract):
    id: Text
    entity: Text
    type: Text
    expires: Day
    present_fields: Annotated[list[Text], Field(max_length=20)]


class KYC(Context):
    policy: KYCPolicy
    required_fields: dict[Text, Annotated[list[Text], Field(min_length=1, max_length=20)]]
    documents: Annotated[list[KYCDocument], Field(max_length=50)]


INPUTS = {
    "001": Reconciliation,
    "008": SOP,
    "012": LC,
    "021": ClientMeeting,
    "022": AnnualReview,
    "027": Portfolio,
    "031": Spread,
    "033": Covenant,
    "091": KYC,
}
