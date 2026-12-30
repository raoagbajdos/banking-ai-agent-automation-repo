"""Pack the private local CLI and exercise real offline npx execution outside the checkout."""

import json
import os
import subprocess
import tarfile
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from banking_agents.common import digest, read_json, write_json
from banking_agents.discovery import implemented_ids

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="banking-npx-") as temporary:
        work = Path(temporary)
        env = {**os.environ, "npm_config_cache": str(work / "npm-cache")}
        packed = subprocess.run(
            [
                "npm",
                "pack",
                str(ROOT / "packages/cli"),
                "--pack-destination",
                str(work),
                "--ignore-scripts",
                "--json",
            ],
            check=True,
            capture_output=True,
            text=True,
            cwd=work,
            env=env,
        )
        tarball = work / json.loads(packed.stdout)[0]["filename"]
        with tarfile.open(tarball) as archive:
            names = archive.getnames()
            assert not any("node_modules" in n or ".." in Path(n).parts for n in names)
            member = archive.extractfile("package/package.json")
            assert member is not None
            assert json.load(member)["private"] is True
        prefix = [
            "npx",
            "--offline",
            "--yes",
            "--package",
            str(tarball),
            "banking-agent",
            "--root",
            str(ROOT),
        ]
        inventory = subprocess.run(
            prefix + ["list", "--implemented", "--json"],
            cwd=work,
            env=env,
            check=True,
            capture_output=True,
            text=True,
        )
        rows = json.loads(inventory.stdout)
        assert {row["id"] for row in rows} == set(implemented_ids(ROOT))
        subprocess.run(
            prefix + ["demo", "032", "--mode", "deterministic", "--output", "draft output"],
            cwd=work,
            env=env,
            check=True,
        )
        result = read_json(work / "draft output/result.json")
        assert {m["name"]: m["value"] for m in result["metrics"]} == {
            "net_debt": "45000000.00",
            "net_leverage": "2.50",
            "interest_coverage": "5.00",
            "ratio_headroom": "0.50",
        }
        assert (work / "draft output/credit-memo.docx").is_file()
        write_json(
            ROOT / "evals/npx-results.json",
            {
                "checked_date": datetime.now(timezone.utc).date().isoformat(),
                "node": subprocess.check_output(["node", "--version"], text=True).strip(),
                "npm": subprocess.check_output(["npm", "--version"], text=True).strip(),
                "tarball_sha256": digest(tarball),
                "registry_publication": "none; private local tarball",
                "npm_network": "--offline with isolated empty npm cache",
                "checks": [
                    "private package",
                    "safe tarball paths",
                    "outside-checkout invocation",
                    f"{len(implemented_ids(ROOT))} implemented entries",
                    "path containing spaces",
                    "actual DOCX",
                    "four independent credit metrics",
                ],
                "status": "passed",
            },
        )
    print(
        "Private local tarball passed real offline npx inventory and credit-demo checks; no registry publication."
    )


if __name__ == "__main__":
    main()
