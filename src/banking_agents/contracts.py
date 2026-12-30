"""Versioned observable results. No private model reasoning is recorded."""

import json
from dataclasses import asdict, dataclass, field
from typing import Literal


class Contract:
    # Pydantic is used only to generate schemas in the developer build. Runtime
    # contracts are plain typed dataclasses, portable to restricted skill hosts.
    __pydantic_config__ = {"extra": "forbid", "strict": True}

    def model_dump(self, exclude=None):
        return {k: v for k, v in asdict(self).items() if k not in (exclude or set())}

    def model_dump_json(self):
        return json.dumps(self.model_dump(), allow_nan=False)


@dataclass(kw_only=True)
class Evidence(Contract):
    source_id: str
    document: str
    version: str
    locator: str
    sha256: str
    kind: Literal["observed", "assumed"] = "observed"


@dataclass(kw_only=True)
class Metric(Contract):
    name: str
    value: str | None
    unit: str
    status: Literal["computed", "unavailable"]
    formula: str
    source_ids: list[str]
    reason: str | None = None


@dataclass(kw_only=True)
class Check(Contract):
    name: str
    status: Literal["pass", "warning", "unavailable"]
    detail: str
    source_ids: list[str]


@dataclass(kw_only=True)
class Artifact(Contract):
    name: str
    format: Literal["docx", "xlsx", "pptx", "html", "json"]
    mime_type: str
    sha256: str


@dataclass(kw_only=True)
class Entry(Contract):
    category: str
    item: str
    detail: str
    source_ids: list[str]


@dataclass(kw_only=True)
class TableRow(Contract):
    values: list[str | None]
    source_ids: list[str]
    formulas: dict[str, str] = field(default_factory=dict)


@dataclass(kw_only=True)
class Table(Contract):
    name: str
    columns: list[str]
    numeric_columns: list[int]
    rows: list[TableRow] = field(default_factory=list)


@dataclass(kw_only=True)
class Result(Contract):
    schema_version: Literal["1.0"] = "1.0"
    workflow_id: str
    status: Literal["draft", "partial"]
    mode: Literal["deterministic"] = "deterministic"
    synthetic: Literal[True] = True
    subject: str
    metrics: list[Metric]
    checks: list[Check]
    evidence: list[Evidence]
    limitations: list[str]
    entries: list[Entry] = field(default_factory=list)
    tables: list[Table] = field(default_factory=list)
    review_required: Literal[True] = True
    artifacts: list[Artifact] = field(default_factory=list)


@dataclass(kw_only=True)
class RunEvent(Contract):
    stage: Literal["validate", "calculate", "render", "complete", "failed"]
    status: Literal["pass", "warning", "failed"]
    detail: str


@dataclass(kw_only=True)
class RunRecord(Contract):
    schema_version: Literal["1.0"] = "1.0"
    run_id: str
    workflow_id: str
    mode: Literal["deterministic"] = "deterministic"
    status: Literal["draft", "partial", "failed"]
    started_at: str
    duration_seconds: float
    versions: dict[str, str]
    input_sha256: str
    instruction_sha256: str
    template_sha256: str
    source_sha256: dict[str, str]
    events: list[RunEvent]
    reviewer_decisions: list[str] = field(default_factory=list)
    provider: Literal["none"] = "none"
    model: Literal["none"] = "none"
    model_cost: None = None
    error: str | None = None
