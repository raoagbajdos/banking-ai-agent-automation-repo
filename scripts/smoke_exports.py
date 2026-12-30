"""Exercise every ZIP outside the checkout with only documented host libraries.

Environment setup may download Python packages. The extracted skill itself never
installs packages or uses the network. This is a local test, not a Copilot test.
"""

import json
import os
import subprocess
import tempfile
import zipfile
from pathlib import Path

from banking_agents.common import digest, read_json, write_json
from banking_agents.discovery import implemented_ids
from banking_agents.exporter import export_skill
from banking_agents.registry import package

ROOT = Path(__file__).resolve().parents[1]
IMPLEMENTED = implemented_ids(ROOT)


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
        cases = [(wid, None) for wid in IMPLEMENTED] + [
            (wid, ROOT / "branding/fictional.json") for wid in ("081", "101")
        ]
        for workflow_id, brand_path in cases:
            suffix = "-fictional" if brand_path else ""
            archive = work / f"{workflow_id}{suffix}.zip"
            export_skill(ROOT, workflow_id, archive, brand_path=brand_path)
            pkg = work / (workflow_id + suffix)
            with zipfile.ZipFile(archive) as z:
                assert {"SKILL.md", "LICENSE.txt", "NOTICE.txt", "branding/default.json"} <= set(
                    z.namelist()
                )
                manifest = json.loads((package(ROOT, workflow_id) / "agent.yaml").read_text())
                for asset in [*manifest["native_templates"].values(), manifest["field_dictionary"]]:
                    assert asset in z.namelist()
                assert all(
                    ".." not in Path(n).parts and not Path(n).is_absolute() for n in z.namelist()
                )
                z.extractall(pkg)
            out = work / (workflow_id + suffix + "-output")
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
                    "branding": "fictional" if brand_path else "default",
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
        for workflow_id in ("081", "101"):
            pkg = work / workflow_id
            custom = work / (workflow_id + "-fictional") / "branding/default.json"
            out = work / (workflow_id + "-override-output")
            override_bootstrap = "import runpy,sys; from pathlib import Path; p=Path(sys.argv[1]); sys.path.insert(0,str(p/'scripts')); sys.argv=[str(p/'scripts/run.py'),'--mode','deterministic','--output',sys.argv[2],'--brand',sys.argv[3]]; runpy.run_path(str(p/'scripts/run.py'),run_name='__main__')"
            subprocess.run(
                [str(python), "-I", "-c", override_bootstrap, str(pkg), str(out), str(custom)],
                check=True,
                cwd=work,
                env=environment,
            )
            default = read_json(work / (workflow_id + "-output") / "result.json")
            overridden = read_json(out / "result.json")
            assert overridden["metrics"] == default["metrics"]
            assert overridden["status"] == default["status"]
            results.append(
                {
                    "workflow_id": workflow_id,
                    "branding": "explicit-fictional-override",
                    "status": "passed",
                    "host": "isolated-local-python",
                    "monorepo_available": False,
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
            f"{len(results)} standalone ZIP/branding runs passed in isolated local Python; Copilot installation unverified."
        )


if __name__ == "__main__":
    main()
