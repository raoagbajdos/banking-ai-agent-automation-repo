"""Exercise every ZIP outside the checkout with only documented host libraries.

Environment setup may download Python packages. The extracted skill itself never
installs packages or uses the network. This is a local test, not a Copilot test.
"""

import os
import subprocess
import tempfile
import zipfile
from pathlib import Path

from banking_agents.common import digest, read_json, write_json
from banking_agents.exporter import export_skill
from banking_agents.registry import package

ROOT = Path(__file__).resolve().parents[1]
P0 = ["001", "008", "012", "021", "022", "027", "031", "032", "033", "091"]


def main():
    with tempfile.TemporaryDirectory(prefix="banking-isolated-") as temporary:
        work = Path(temporary)
        subprocess.run(["uv", "venv", str(work / "venv"), "--python", "3.10"], check=True, cwd=work)
        python = work / "venv/bin/python"
        subprocess.run(
            [
                "uv",
                "pip",
                "install",
                "--python",
                str(python),
                "python-docx==1.2.0",
                "python-pptx==1.0.2",
                "openpyxl==3.1.5",
                "XlsxWriter==3.3.7",
            ],
            check=True,
            cwd=work,
        )
        environment = {
            k: v for k, v in os.environ.items() if k not in {"PYTHONPATH", "VIRTUAL_ENV"}
        }
        subprocess.run(
            [
                str(python),
                "-I",
                "-c",
                "import importlib.util; assert importlib.util.find_spec('pydantic') is None; assert importlib.util.find_spec('jsonschema') is None; assert importlib.util.find_spec('banking_agents') is None",
            ],
            check=True,
            cwd=work,
            env=environment,
        )
        results = []
        for workflow_id in P0:
            archive = work / f"{workflow_id}.zip"
            export_skill(ROOT, workflow_id, archive)
            pkg = work / workflow_id
            with zipfile.ZipFile(archive) as z:
                assert "SKILL.md" in z.namelist()
                assert all(
                    ".." not in Path(n).parts and not Path(n).is_absolute() for n in z.namelist()
                )
                z.extractall(pkg)
            out = work / (workflow_id + "-output")
            # -I excludes inherited paths, current directory and editable checkout.
            bootstrap = "import runpy,sys; from pathlib import Path; p=Path(sys.argv[1]); sys.path.insert(0,str(p/'scripts')); sys.argv=[str(p/'scripts/run.py'),'--mode','deterministic','--output',sys.argv[2]]; runpy.run_path(str(p/'scripts/run.py'),run_name='__main__')"
            subprocess.run(
                [str(python), "-I", "-c", bootstrap, str(pkg), str(out)],
                check=True,
                cwd=work,
                env=environment,
            )
            result = read_json(out / "result.json")
            expected = read_json(package(ROOT, workflow_id) / "examples/expected-metrics.json")[
                "metrics"
            ]
            if workflow_id == "032":
                expected = {m["name"]: m["value"] for m in expected}
            assert {m["name"]: m["value"] for m in result["metrics"]} == expected
            results.append(
                {
                    "workflow_id": workflow_id,
                    "status": "passed",
                    "output_status": result["status"],
                    "archive_sha256": digest(archive),
                    "fixture_sha256": digest(pkg / "examples/input.json"),
                    "host": "isolated-local-python",
                    "monorepo_available": False,
                    "pydantic_available": False,
                    "jsonschema_available": False,
                }
            )
        write_json(
            ROOT / "evals/standalone-results.json",
            {
                "checked_date": "2026-12-30",
                "mode": "deterministic",
                "host_installation": "unverified",
                "runtime_libraries": {
                    "python-docx": "1.2.0",
                    "python-pptx": "1.0.2",
                    "openpyxl": "3.1.5",
                    "xlsxwriter": "3.3.7",
                },
                "results": results,
            },
        )
        print(
            "10 standalone ZIPs passed in isolated local Python; Copilot installation unverified."
        )


if __name__ == "__main__":
    main()
