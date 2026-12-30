import re
from pathlib import Path

from .common import WorkflowError, read_json


def catalogue(root: Path):
    return read_json(root / "catalogue" / "catalogue.json")


def department_slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def package(root: Path, workflow_id: str) -> Path:
    if not re.fullmatch(r"[0-9]{3}", workflow_id):
        raise WorkflowError("Workflow ID must be exactly three digits")
    row = next((r for r in catalogue(root)["use_cases"] if r["id"] == workflow_id), None)
    if row is None:
        raise WorkflowError(f"Unknown workflow: {workflow_id}")
    path = root / "agents" / department_slug(row["department"]) / row["slug"]
    if not path.is_dir():
        raise WorkflowError(f"Workflow {workflow_id} is catalogue-only; no runnable package exists")
    return path
