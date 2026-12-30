"""Versioned observable results. No private model reasoning is recorded."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Evidence(Contract):
    source_id: str
    document: str
    version: str
    locator: str
    sha256: str
    kind: Literal["observed", "assumed"] = "observed"


class Metric(Contract):
    name: str
    value: str | None
    unit: str
    status: Literal["computed", "unavailable"]
    formula: str
    source_ids: list[str] = Field(min_length=1)
    reason: str | None = None


class Check(Contract):
    name: str
    status: Literal["pass", "warning", "unavailable"]
    detail: str
    source_ids: list[str]


class Artifact(Contract):
    name: str
    format: Literal["docx", "xlsx", "pptx", "html", "json"]
    mime_type: str
    sha256: str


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
    review_required: Literal[True] = True
    artifacts: list[Artifact] = Field(default_factory=list)


class RunEvent(Contract):
    stage: Literal["validate", "calculate", "render", "complete", "failed"]
    status: Literal["pass", "warning", "failed"]
    detail: str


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
    reviewer_decisions: list[str] = Field(default_factory=list)
    provider: Literal["none"] = "none"
    model: Literal["none"] = "none"
    model_cost: None = None
    error: str | None = None
