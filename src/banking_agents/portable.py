"""Standalone skill entrypoint over the canonical business functions and renderers."""

import argparse
import json
import platform
import tempfile
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

from . import __version__
from .artifacts import render_outputs
from .branding import brand_signature, load_brand
from .common import WorkflowError, digest, read_json, write_json
from .contracts import Artifact, RunEvent, RunRecord
from .credit import calculate_credit_metrics
from .render import inspect_docx, render_credit_memo
from .schema_subset import check_supported, validate_contract
from .workflows import execute

MIMES = {
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    "html": "text/html",
    "json": "application/json",
}


def run_portable(pkg, input_path, output, *, mode, brand_path=None):
    if mode != "deterministic":
        raise WorkflowError("Standalone skill supports explicit deterministic synthetic mode only")
    if output.exists():
        raise WorkflowError("Output directory already exists; choose a new writable directory")
    manifest = json.loads((pkg / "agent.yaml").read_text())
    brand = load_brand(brand_path, pkg)
    schema = read_json(pkg / "input.schema.json")
    check_supported(schema)
    data = read_json(input_path)
    validate_contract(data, schema)
    instruction_path = pkg / manifest["instructions"]
    if not instruction_path.read_text().strip():
        raise WorkflowError("Empty canonical runtime instruction")
    template_path = pkg / manifest["template"]
    template = template_path.read_text()
    started = time.monotonic()
    record = RunRecord(
        run_id=str(uuid.uuid4()),
        workflow_id=manifest["id"],
        status="failed",
        started_at=datetime.now(timezone.utc).isoformat(),
        duration_seconds=0.0,
        versions={
            "brand_sha256": brand_signature(brand),
            "code": __version__,
            "workflow": manifest["version"],
            "python": platform.python_version(),
        },
        input_sha256=digest(input_path),
        instruction_sha256=digest(instruction_path),
        template_sha256=digest(template_path),
        source_sha256={},
        events=[
            RunEvent(
                stage="validate",
                status="pass",
                detail="Portable supported-subset input validation; instruction loaded",
            )
        ],
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temporary:
        stage = Path(temporary)
        try:
            wid = manifest["id"]
            result = (
                calculate_credit_metrics(data, input_path.parent)
                if wid == "032"
                else execute(wid, data, input_path)
            )
            record.source_sha256 = {e.document: e.sha256 for e in result.evidence}
            record.events.append(
                RunEvent(
                    stage="calculate",
                    status="pass",
                    detail="Canonical bounded business functions complete",
                )
            )
            if "pdf" in data.get("requested_formats", []):
                result.status = "partial"
                result.limitations.append(
                    "Requested PDF unavailable: no converter configured in this standalone script; DOCX and JSON available."
                )
            if wid == "032":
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
            for path in stage.iterdir():
                ext = path.suffix[1:]
                result.artifacts.append(
                    Artifact(name=path.name, format=ext, mime_type=MIMES[ext], sha256=digest(path))
                )
            output_schema = read_json(pkg / "output.schema.json")
            check_supported(output_schema)
            validate_contract(result.model_dump(), output_schema)
            write_json(stage / "result.json", result.model_dump())
            write_json(stage / "evidence.json", [e.model_dump() for e in result.evidence])
            record.status = result.status
            record.events.append(
                RunEvent(
                    stage="complete",
                    status="warning" if result.status == "partial" else "pass",
                    detail="Synthetic draft requires human review; host unverified",
                )
            )
        except Exception as exc:
            record.error = str(exc)
            record.events.append(
                RunEvent(stage="failed", status="failed", detail="No successful artifacts released")
            )
            record.duration_seconds = time.monotonic() - started
            output.mkdir()
            write_json(output / "run.json", record.model_dump())
            raise
        record.duration_seconds = time.monotonic() - started
        write_json(stage / "run.json", record.model_dump())
        stage.rename(output)
    return result


def main(pkg):
    parser = argparse.ArgumentParser(
        description="Standalone original synthetic deterministic banking skill"
    )
    parser.add_argument("--mode", required=True, choices=["deterministic"])
    parser.add_argument("--input", type=Path, default=pkg / "examples/input.json")
    parser.add_argument(
        "--brand", type=Path, help="Optional local branding JSON; bundled profile is the default"
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="New writable directory for drafts; source package may be read-only",
    )
    args = parser.parse_args()
    try:
        result = run_portable(pkg, args.input, args.output, mode=args.mode, brand_path=args.brand)
    except (ValueError, OSError, KeyError, ImportError) as exc:
        parser.exit(1, f"Standalone run failed: {exc}\n")
    print(f"SYNTHETIC • DETERMINISTIC • {result.status.upper()} • reviewer required: {args.output}")
