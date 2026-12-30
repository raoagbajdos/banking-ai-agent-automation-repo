"""Fail closed on package omissions and unsafe resource references."""

import re
from collections import Counter
from pathlib import Path

import jsonschema
import yaml

from .common import WorkflowError, read_json
from .registry import catalogue, package
from .workflow_registry import ALL_HANDLERS

REQUIRED = [
    "agent.yaml",
    "README.md",
    "AGENTS.md",
    "SKILL.md",
    "instruction.md",
    "input.schema.json",
    "output.schema.json",
    "assets",
    "scripts",
    "references",
    "examples/input.json",
    "examples/difficult-input.json",
    "examples/expected-metrics.json",
    "evals",
]


def safe_resource(pkg: Path, relative: str) -> Path:
    path = pkg / relative
    if (
        Path(relative).is_absolute()
        or ".." in Path(relative).parts
        or path.is_symlink()
        or not path.resolve().is_relative_to(pkg.resolve())
    ):
        raise WorkflowError(f"Unsafe resource path: {relative}")
    if not path.exists():
        raise WorkflowError(f"Missing bundled resource: {relative}")
    return path


def validate(root: Path):
    data = catalogue(root)
    jsonschema.validate(data, read_json(root / "schemas/catalogue.schema.json"))
    original = read_json(root / "docs/design/build-pack/catalogue.json")
    rows = data["use_cases"]
    core = original["use_cases"]
    if [r["id"] for r in rows[: len(core)]] != [r["id"] for r in core] or len(
        {r["id"] for r in rows}
    ) != len(rows):
        raise WorkflowError(
            "Catalogue must preserve the original ordered core and unique additive IDs"
        )
    if any(int(r["id"]) <= max(int(c["id"]) for c in core) for r in rows[len(core) :]):
        raise WorkflowError("Additive IDs must follow the immutable original core")
    for actual, supplied in zip(rows[: len(core)], core, strict=True):
        for key in ("slug", "department", "priority", "name"):
            if actual[key] != supplied[key]:
                raise WorkflowError(f"Changed catalogue identity: {actual['id']}/{key}")
    counts = Counter(r["department"] for r in rows)
    if {d["name"]: d["count"] for d in data["departments"]} != dict(counts):
        raise WorkflowError("Declared department groups do not match the catalogue rows")
    if len({d["name"] for d in data["departments"]}) != len(data["departments"]) or len(
        {r["slug"] for r in rows}
    ) != len(rows):
        raise WorkflowError("Expected unique departmental names and workflow slugs")
    checked = 0
    manifest_schema = read_json(root / "schemas/manifest.schema.json")
    for manifest_path in sorted((root / "agents").glob("*/*/agent.yaml")):
        pkg = manifest_path.parent
        manifest = yaml.safe_load(manifest_path.read_text())
        jsonschema.validate(manifest, manifest_schema)
        implemented_functions = {handler.__name__ for handler in ALL_HANDLERS.values()} | {
            "calculate_credit_metrics",
            "render_credit_memo",
            "render_outputs",
        }
        if not set(manifest["required_tools"]) <= implemented_functions:
            raise WorkflowError("Manifest declares an unimplemented business function")
        if package(root, manifest["id"]) != pkg:
            raise WorkflowError("Manifest location/identity mismatch")
        for path in REQUIRED:
            safe_resource(pkg, path)
        safe_resource(pkg, manifest["template"])
        for relative in manifest.get("native_templates", {}).values():
            safe_resource(pkg, relative)
        if manifest.get("field_dictionary"):
            safe_resource(pkg, manifest["field_dictionary"])
        skill = (pkg / "SKILL.md").read_text()
        if not skill.startswith("---\n"):
            raise WorkflowError("SKILL.md requires YAML frontmatter")
        metadata = yaml.safe_load(skill.split("---", 2)[1])
        if (
            metadata["name"] != pkg.name
            or len(metadata["name"]) > 64
            or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", metadata["name"])
        ):
            raise WorkflowError("Invalid skill name")
        if (
            not isinstance(metadata["description"], str)
            or not 1 <= len(metadata["description"]) <= 1024
        ):
            raise WorkflowError("Invalid skill description")
        for link in re.findall(r"\]\(([^)]+)\)", skill):
            safe_resource(pkg, link)
        for name in ("input", "output"):
            schema = read_json(pkg / f"{name}.schema.json")
            jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.validate(
            read_json(pkg / "examples/input.json"), read_json(pkg / "input.schema.json")
        )
        checked += 1
    return f"Catalogue: {len(rows)} IDs / {len(counts)} departments; {checked} source package(s) validated. Host and domain validation remain separate."
