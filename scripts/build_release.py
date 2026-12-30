"""Build local versioned source, catalogue and personal-skill assets; never publishes."""

import hashlib
import subprocess
import zipfile
from pathlib import Path

from check_release import check

from banking_agents import __version__
from banking_agents.common import WorkflowError, write_json
from banking_agents.exporter import export_skill
from banking_agents.registry import catalogue
from banking_agents.site import build_site

ROOT = Path(__file__).resolve().parents[1]
VERSION = __version__
IMPLEMENTED = [
    r for r in catalogue(ROOT)["use_cases"] if r["implementation_status"] == "deterministic-demo"
]


def archive_files(destination, files):
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for relative, path in sorted(files):
            if path.is_symlink() or ".." in Path(relative).parts or Path(relative).is_absolute():
                raise WorkflowError("Unsafe archive path")
            info = zipfile.ZipInfo(relative, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())


def main():
    destination = ROOT / "exports" / VERSION
    if destination.exists():
        raise WorkflowError(
            "Versioned export directory exists; choose a new release version rather than overwrite"
        )
    destination.mkdir(parents=True)
    for row in IMPLEMENTED:
        export_skill(ROOT, row["id"], destination / "skills" / f"{row['id']}-{row['slug']}.zip")
    site = ROOT / "dist" / f"site-{VERSION}"
    build_site(ROOT, site)
    archive_files(
        destination / f"banking-agent-kit-catalogue-{VERSION}.zip",
        [(str(p.relative_to(site)), p) for p in site.rglob("*") if p.is_file()],
    )
    tracked = [
        p
        for p in subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
        if p and not p.startswith("exports/")
    ]
    check(tracked)
    archive_files(
        destination / f"banking-agent-kit-source-{VERSION}.zip",
        [(p, ROOT / p) for p in tracked if (ROOT / p).is_file()],
    )
    hashes = {
        str(p.relative_to(destination)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(destination.rglob("*.zip"))
    }
    write_json(destination / "checksums.json", hashes)
    write_json(
        destination / "coverage.json",
        {
            "catalogue_specifications": len(catalogue(ROOT)["use_cases"]),
            "deterministic_demos": len(IMPLEMENTED),
            "live_model_evaluations": 0,
            "verified_host_integrations": 0,
            "domain_review": "pending",
            "full_artifact_layout_review": "pending",
            "remaining_specifications": len(catalogue(ROOT)["use_cases"]) - len(IMPLEMENTED),
            "public_publication": "not-authorised",
        },
    )
    print(f"Built local {VERSION} assets in {destination}; no public publication.")


if __name__ == "__main__":
    main()
