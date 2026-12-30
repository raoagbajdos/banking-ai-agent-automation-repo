"""Synchronous bounded local runs, staged artifacts, explicit deterministic selection."""

import importlib.metadata
import tempfile
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

import jsonschema
import yaml

from . import __version__
from .artifacts import render_outputs
from .branding import brand_signature, load_brand
from .common import WorkflowError, digest, read_json, write_json
from .contracts import Artifact, RunEvent, RunRecord
from .credit import calculate_credit_metrics
from .registry import package
from .render import inspect_docx, render_credit_memo
from .workflows import execute

MIMES = {
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    "html": "text/html",
    "json": "application/json",
}


def run(
    root: Path,
    workflow_id: str,
    input_path: Path,
    output_dir: Path,
    *,
    mode: str,
    source_dir: Path | None = None,
    brand_path: Path | None = None,
):
    if mode != "deterministic":
        raise WorkflowError(
            "Live mode is unavailable: no evaluated provider adapter is configured. Select --mode deterministic for the labelled local demo."
        )
    pkg = package(root, workflow_id)
    brand = load_brand(brand_path, root)
    manifest = yaml.safe_load((pkg / "agent.yaml").read_text())
    if manifest["status"]["implementation"] != "implemented":
        raise WorkflowError(f"Workflow {workflow_id} is not implemented")
    if output_dir.exists():
        raise WorkflowError(
            "Output directory already exists; choose a new run directory to preserve earlier work"
        )
    if input_path.is_symlink():
        raise WorkflowError("Symlinked input is not permitted")
    data = read_json(input_path)
    jsonschema.Draft202012Validator(read_json(pkg / "input.schema.json")).validate(data)
    instruction_path = pkg / "instruction.md"
    instruction = instruction_path.read_text(encoding="utf-8")
    if not instruction.strip():
        raise WorkflowError("Canonical runtime instruction is empty")
    template_path = pkg / manifest["template"]
    template = template_path.read_text(encoding="utf-8")
    sources = source_dir or input_path.parent
    started = time.monotonic()
    record = RunRecord(
        run_id=str(uuid.uuid4()),
        workflow_id=workflow_id,
        status="failed",
        started_at=datetime.now(timezone.utc).isoformat(),
        duration_seconds=0.0,
        versions={
            "brand_sha256": brand_signature(brand),
            "code": __version__,
            "workflow": manifest["version"],
            "business_definition": manifest["business_definition_version"],
            "python-docx": importlib.metadata.version("python-docx"),
            "pydantic": importlib.metadata.version("pydantic"),
        },
        input_sha256=digest(input_path),
        instruction_sha256=digest(instruction_path),
        template_sha256=digest(template_path),
        source_sha256={},
        events=[
            RunEvent(
                stage="validate",
                status="pass",
                detail="Input schema and canonical instruction loaded",
            )
        ],
    )
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".banking-stage-", dir=output_dir.parent) as tmp:
        stage = Path(tmp)
        try:
            result = (
                calculate_credit_metrics(data, sources)
                if workflow_id == "032"
                else execute(workflow_id, data, input_path)
            )
            record.source_sha256 = {e.document: e.sha256 for e in result.evidence}
            record.events.append(
                RunEvent(
                    stage="calculate",
                    status="pass",
                    detail="Source reconciliation and Decimal calculations complete",
                )
            )
            if "pdf" in data.get("requested_formats", []):
                result.status = "partial"
                result.limitations.append(
                    "Requested PDF unavailable: no supported PDF converter is configured. Editable DOCX and JSON remain available."
                )
            if workflow_id == "032":
                render_credit_memo(result, data, template, stage / "credit-memo.docx", brand=brand)
                inspect_docx(stage / "credit-memo.docx")
            else:
                render_outputs(
                    result,
                    data,
                    template,
                    manifest["slug"].replace("-", " ").title(),
                    manifest["outputs"],
                    stage,
                    brand=brand,
                )
            for artifact_path in stage.iterdir():
                ext = artifact_path.suffix[1:]
                result.artifacts.append(
                    Artifact(
                        name=artifact_path.name,
                        format=ext,
                        mime_type=MIMES[ext],
                        sha256=digest(artifact_path),
                    )
                )
            jsonschema.Draft202012Validator(read_json(pkg / "output.schema.json")).validate(
                result.model_dump()
            )
            write_json(stage / "result.json", result.model_dump())
            write_json(stage / "evidence.json", [e.model_dump() for e in result.evidence])
            record.events.append(
                RunEvent(
                    stage="render",
                    status="pass",
                    detail="Editable artifact reopened and structured result validated; visual review separate",
                )
            )
            record.status = result.status
            record.events.append(
                RunEvent(
                    stage="complete",
                    status="warning" if result.status == "partial" else "pass",
                    detail="Synthetic draft requires an accountable reviewer",
                )
            )
        except Exception as exc:
            record.error = str(exc)
            record.events.append(
                RunEvent(stage="failed", status="failed", detail="No successful artifacts released")
            )
            record.duration_seconds = time.monotonic() - started
            output_dir.mkdir()
            write_json(output_dir / "run.json", record.model_dump())
            raise
        record.duration_seconds = time.monotonic() - started
        write_json(stage / "run.json", record.model_dump())
        Path(tmp).rename(output_dir)
    return result
