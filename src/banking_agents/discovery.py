"""Observable local capabilities; never infer provider or tenant readiness."""

import importlib.metadata
import platform
from pathlib import Path

from . import __version__
from .common import WorkflowError
from .registry import catalogue, department_slug


def workflow_inventory(root: Path) -> list[dict[str, object]]:
    data = catalogue(root)
    return [
        {
            "id": row["id"],
            "name": row["name"],
            "department": row["department"],
            "status": "deterministic-demo"
            if (
                root / "agents" / department_slug(row["department"]) / row["slug"] / "agent.yaml"
            ).is_file()
            else "catalogue-only",
            "priority": row["priority"],
        }
        for row in data["use_cases"]
    ]


def capability_report(root: Path) -> dict[str, object]:
    if not (root / "catalogue/catalogue.json").is_file() or not (root / "agents").is_dir():
        raise WorkflowError(
            "Source checkout not found. Run from the checkout root or pass --root <checkout> before the command."
        )
    inventory = workflow_inventory(root)
    versions = {}
    for name in (
        "pydantic",
        "jsonschema",
        "PyYAML",
        "python-docx",
        "openpyxl",
        "python-pptx",
        "XlsxWriter",
    ):
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            versions[name] = "missing"
    return {
        "version": __version__,
        "python": platform.python_version(),
        "root": str(root.resolve()),
        "catalogue_entries": len(inventory),
        "deterministic_demos": sum(row["status"] == "deterministic-demo" for row in inventory),
        "dependencies": versions,
        "local_mode": "deterministic-synthetic-only",
        "live_model_adapter": "not-implemented",
        "pdf_conversion": "not-configured",
        "copilot": "export-available; tenant-unverified",
        "foundry": "integration-guide-only; unverified",
        "aws_agentcore": "integration-guide-only; unverified",
        "teams": "manual-sharing-guide; hosted-agent-unverified",
    }


def implemented_ids(root: Path) -> list[str]:
    return [
        str(row["id"]) for row in workflow_inventory(root) if row["status"] == "deterministic-demo"
    ]
