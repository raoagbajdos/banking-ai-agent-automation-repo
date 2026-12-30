"""Deterministic personal-skill archives, with an explicit runtime dependency closure."""

import ast
import json
import re
import zipfile
from pathlib import Path

import yaml

from . import __version__
from .branding import load_brand, public_brand
from .common import WorkflowError, digest, read_json
from .registry import package
from .schema_subset import check_supported
from .validate import safe_resource

MODULES = [
    "branding",
    "treasury",
    "trading",
    "workflow_registry",
    "__init__",
    "common",
    "contracts",
    "credit",
    "workflows",
    "render",
    "artifacts",
    "schema_subset",
    "portable",
]
HOST_LIBRARIES = {"docx", "openpyxl", "pptx", "xlsxwriter"}
STANDARD = {
    "base64",
    "functools",
    "copy",
    "struct",
    "zoneinfo",
    "argparse",
    "collections",
    "csv",
    "dataclasses",
    "datetime",
    "decimal",
    "hashlib",
    "html",
    "json",
    "pathlib",
    "platform",
    "re",
    "tempfile",
    "textwrap",
    "time",
    "typing",
    "uuid",
}


def export_skill(root: Path, workflow_id: str, destination: Path, brand_path=None):
    pkg = package(root, workflow_id)
    manifest = yaml.safe_load((pkg / "agent.yaml").read_text())
    if destination.exists():
        raise WorkflowError("Archive already exists; refusing to overwrite")
    for name in ("input", "output"):
        check_supported(read_json(pkg / f"{name}.schema.json"))
    content = {}
    sources = {}

    def add(source, target):
        if source.is_symlink() or not source.is_file():
            raise WorkflowError(f"Unsafe export source: {source.name}")
        if source.stat().st_size > 1_000_000:
            raise WorkflowError("Export resource exceeds local 1 MB allowlist limit")
        content[target] = source.read_bytes()
        sources[target] = {
            "source": str(source.relative_to(root))
            if source.is_relative_to(root)
            else "external-local-brand/" + source.name,
            "sha256": digest(source),
        }

    for name in [
        "agent.yaml",
        "instruction.md",
        "input.schema.json",
        "output.schema.json",
        manifest["template"],
        "references/definitions.md",
        "examples/input.json",
        "examples/difficult-input.json",
        "examples/expected-metrics.json",
    ]:
        add(safe_resource(pkg, name), name)
    if workflow_id == "032":
        for name in ("borrower-facts.csv", "terms.json"):
            add(safe_resource(pkg, "examples/" + name), "examples/" + name)
    for relative in manifest.get("native_templates", {}).values():
        add(safe_resource(pkg, relative), relative)
    if manifest.get("field_dictionary"):
        add(safe_resource(pkg, manifest["field_dictionary"]), manifest["field_dictionary"])
    brand = load_brand(brand_path, root)
    profile = public_brand(brand)
    if brand.get("_logo_path"):
        add(Path(brand["_logo_path"]), "branding/assets/logo.png")
        profile["logo"] = "assets/logo.png"
    content["branding/default.json"] = (json.dumps(profile, indent=2) + "\n").encode()
    for name in MODULES:
        source = root / "src/banking_agents" / f"{name}.py"
        tree = ast.parse(source.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports = {n.name.split(".")[0] for n in node.names}
            elif isinstance(node, ast.ImportFrom) and node.level == 0:
                imports = {(node.module or "").split(".")[0]}
            else:
                continue
            if imports - STANDARD - HOST_LIBRARIES:
                raise WorkflowError(
                    f"Unavailable/undeclared host imports: {imports - STANDARD - HOST_LIBRARIES}"
                )
        add(source, f"scripts/banking_agents/{name}.py")
    add(root / "LICENSE", "LICENSE.txt")
    add(root / "NOTICE", "NOTICE.txt")
    metadata = yaml.safe_load((pkg / "SKILL.md").read_text().split("---", 2)[1])
    # Generated host instructions name their canonical sources in export-provenance.json.
    content["SKILL.md"] = (
        "---\n" + yaml.safe_dump(metadata, sort_keys=True) + "---\n\n"
        "Read [canonical workflow instructions](instruction.md) and [definitions](references/definitions.md).\n"
        "Use [the bundled template]("
        + manifest["template"]
        + ") and [input contract](input.schema.json).\n"
        "Read [runtime requirements](runtime-requirements.json) before running [the bounded script](scripts/run.py).\n"
        "For the no-key example, run `python scripts/run.py --mode deterministic --output <new-writable-directory>`.\n"
        "Branding defaults are in [branding/default.json](branding/default.json); use `--brand <local-profile.json>` to override without changing calculations. Native templates and field guidance are bundled under assets; Python definitions control future runs.\n"
        "The default [fixture](examples/input.json) is original synthetic data. For custom synthetic input, pass `--input <file.json>`; credit inputs require their matching CSV and terms beside the input.\n"
        "Never install packages or use network calls. If a runtime library is absent, report the unsupported environment; do not substitute invented outputs.\n"
        "Return actual editable drafts, result.json, evidence.json and run.json. Explain unresolved checks and required reviewer decisions.\n"
        "Host installation and live model quality are unverified; a local deterministic run proves neither. No external action tools.\n"
    ).encode()
    content[
        "scripts/run.py"
    ] = b'''"""Generated standalone entrypoint; sources in export-provenance.json."""
from pathlib import Path
import sys
try:
    from banking_agents.portable import main
except ImportError as exc:
    raise SystemExit("Unsupported runtime: a documented preinstalled library is missing: " + str(exc))
if __name__ == "__main__":
    main(Path(__file__).resolve().parents[1])
'''
    requirements = {
        "python": ">=3.10",
        "preinstalled_libraries": sorted(HOST_LIBRARIES),
        "package_installation": False,
        "network": False,
        "mode": "deterministic",
        "tenant_prerequisites": [
            "Microsoft Copilot Premium",
            "personal skill uploads enabled",
            "tenant does not use Information Barriers",
        ],
        "host_validation": "unverified",
        "source_checked": "2026-12-30",
        "source": "https://learn.microsoft.com/en-us/plugins/declarative-agent-skills#available-packages-and-tools",
        "pdf": "unsupported by this entrypoint",
        "schema_validation": "bounded supported subset; unknown keywords rejected at export",
    }
    content["runtime-requirements.json"] = (json.dumps(requirements, indent=2) + "\n").encode()
    content["README.md"] = (
        f"# {manifest['slug']} standalone personal skill\n\n"
        "Synthetic deterministic preview. Read SKILL.md, runtime-requirements.json and instruction.md.\n"
        "Requires Python 3.10+ and preinstalled python-docx, python-pptx, openpyxl and xlsxwriter. No package installation or network at runtime.\n"
        "Run `python scripts/run.py --mode deterministic --output <new-writable-directory>`.\n"
        "For eligible tenants, upload this ZIP using the current personal skill upload flow only after checking organisational policy. No installation has been verified.\n"
        "This is not a Copilot Studio solution or Microsoft app/plugin package. No live model, domain or production approval is implied.\n"
    ).encode()
    provenance = {
        "exporter_version": __version__,
        "target": "m365-personal-skill",
        "workflow_id": workflow_id,
        "canonical_skill": str((pkg / "SKILL.md").relative_to(root)),
        "sources": sources,
        "generated": [
            "SKILL.md",
            "README.md",
            "scripts/run.py",
            "runtime-requirements.json",
            "export-provenance.json",
        ],
    }
    content["export-provenance.json"] = (
        json.dumps(provenance, indent=2, sort_keys=True) + "\n"
    ).encode()
    for name in re.findall(r"\]\(([^)]+)\)", content["SKILL.md"].decode()):
        if name not in content:
            raise WorkflowError("Missing standalone skill reference: " + name)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, payload in sorted(content.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, payload)
    return destination
