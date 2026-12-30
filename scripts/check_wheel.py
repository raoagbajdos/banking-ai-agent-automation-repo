"""Install the built wheel in a clean environment and use explicit checkout resources."""

import json
import os
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from banking_agents import __version__
from banking_agents.common import digest, read_json, write_json
from banking_agents.discovery import implemented_ids

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    wheel = ROOT / "dist" / f"banking_agent_kit-{__version__}-py3-none-any.whl"
    if not wheel.is_file():
        raise SystemExit("Build the current wheel first with uv build")
    with tempfile.TemporaryDirectory(prefix="banking-wheel-") as temporary:
        work = Path(temporary)
        python = work / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        environment = {
            key: value
            for key, value in os.environ.items()
            if key not in {"PYTHONPATH", "VIRTUAL_ENV", "UV_PROJECT_ENVIRONMENT"}
        }
        requirements = work / "requirements.txt"
        exported = subprocess.check_output(
            [
                "uv",
                "export",
                "--locked",
                "--no-dev",
                "--no-emit-project",
                "--no-header",
                "--format",
                "requirements-txt",
            ],
            cwd=ROOT,
            env=environment,
            text=True,
        )
        requirements.write_text(exported)
        subprocess.run(
            ["uv", "venv", str(work / "venv"), "--python", "3.10"],
            cwd=work,
            env=environment,
            check=True,
        )
        subprocess.run(
            [
                "uv",
                "pip",
                "install",
                "--python",
                str(python),
                "--offline",
                "--require-hashes",
                "-r",
                str(requirements),
            ],
            cwd=work,
            env=environment,
            check=True,
        )
        subprocess.run(
            ["uv", "pip", "install", "--python", str(python), "--offline", "--no-deps", str(wheel)],
            cwd=work,
            env=environment,
            check=True,
        )
        output = subprocess.check_output(
            [
                str(python),
                "-I",
                "-m",
                "banking_agents",
                "--root",
                str(ROOT),
                "list",
                "--implemented",
                "--json",
            ],
            cwd=work,
            env=environment,
            text=True,
        )
        assert {row["id"] for row in json.loads(output)} == set(implemented_ids(ROOT))
        subprocess.run(
            [
                str(python),
                "-I",
                "-m",
                "banking_agents",
                "--root",
                str(ROOT),
                "demo",
                "032",
                "--mode",
                "deterministic",
                "--output",
                str(work / "draft"),
            ],
            cwd=work,
            env=environment,
            check=True,
        )
        result = read_json(work / "draft/result.json")
        assert {metric["name"]: metric["value"] for metric in result["metrics"]} == {
            "net_debt": "45000000.00",
            "net_leverage": "2.50",
            "interest_coverage": "5.00",
            "ratio_headroom": "0.50",
        }
        write_json(
            ROOT / "evals/packaging-results.json",
            {
                "checked_date": datetime.now(timezone.utc).date().isoformat(),
                "version": __version__,
                "wheel_sha256": digest(wheel),
                "installation": "clean venv; wheel, no editable install; locked cached dependencies",
                "resources": "explicit --root points to checkout; resources are not bundled in wheel",
                "checks": [
                    "python -I module entrypoint",
                    f"{len(implemented_ids(ROOT))} implemented workflows",
                    "actual credit DOCX and expected metrics",
                ],
                "status": "passed",
            },
        )
    print(
        "Built wheel passed clean non-editable installation and explicit-checkout execution checks."
    )


if __name__ == "__main__":
    main()
