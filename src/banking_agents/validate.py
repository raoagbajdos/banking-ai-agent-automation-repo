"""Fail closed on package omissions and unsafe resource references."""

import re
from collections import Counter
from pathlib import Path

import jsonschema
import yaml

from .common import WorkflowError, read_json
from .registry import catalogue, package
from .workflows import HANDLERS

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
    if [r["id"] for r in rows] != [r["id"] for r in original["use_cases"]] or len(
        {r["id"] for r in rows}
    ) != 100:
        raise WorkflowError("Catalogue must preserve all 100 unique ordered IDs")
    for actual, supplied in zip(rows, original["use_cases"], strict=True):
        for key in ("slug", "department", "priority", "name"):
            if actual[key] != supplied[key]:
                raise WorkflowError(f"Changed catalogue identity: {actual['id']}/{key}")
    counts = Counter(r["department"] for r in rows)
    if len(counts) != 10 or set(counts.values()) != {10}:
        raise WorkflowError("Expected ten departmental groups of ten")
    if {d["name"]: d["count"] for d in data["departments"]} != dict(counts):
        raise WorkflowError("Declared department groups do not match the catalogue rows")
    if len({r["slug"] for r in rows}) != 100 or sum(r["priority"] == "P0" for r in rows) != 10:
        raise WorkflowError("Expected unique slugs and exactly ten P0 workflows")
    checked = 0
    manifest_schema = read_json(root / "schemas/manifest.schema.json")
    for manifest_path in sorted((root / "agents").glob("*/*/agent.yaml")):
        pkg = manifest_path.parent
        manifest = yaml.safe_load(manifest_path.read_text())
        jsonschema.validate(manifest, manifest_schema)
        implemented_functions = {handler.__name__ for handler in HANDLERS.values()} | {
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
    return f"Catalogue: 100 IDs / 10 departments; {checked} source package(s) validated. Host and domain validation remain separate."
