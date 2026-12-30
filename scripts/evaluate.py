"""Publish reproducible normal-fixture evaluation observations, independently of domain review."""

import tempfile
from pathlib import Path

from banking_agents.common import digest, read_json, write_json
from banking_agents.discovery import implemented_ids
from banking_agents.registry import package
from banking_agents.runner import run

ROOT = Path(__file__).resolve().parents[1]
IMPLEMENTED = implemented_ids(ROOT)


def main():
    observations = []
    with tempfile.TemporaryDirectory(prefix="banking-eval-") as temporary:
        for workflow_id in IMPLEMENTED:
            pkg = package(ROOT, workflow_id)
            out = Path(temporary) / workflow_id
            result = run(ROOT, workflow_id, pkg / "examples/input.json", out, mode="deterministic")
            expected = read_json(pkg / "examples/expected-metrics.json")["metrics"]
            if workflow_id == "032":
                expected = {m["name"]: m["value"] for m in expected}
            actual = {m.name: m.value for m in result.metrics}
            if actual != expected:
                raise AssertionError(
                    f"Independent expected metrics differ for {workflow_id}: {actual}"
                )
            record = read_json(out / "run.json")
            observations.append(
                {
                    "workflow_id": workflow_id,
                    "fixture_sha256": digest(pkg / "examples/input.json"),
                    "expected_metrics": expected,
                    "observed_metrics": actual,
                    "status": "passed",
                    "output_status": result.status,
                    "artifact_formats": [a.format for a in result.artifacts],
                    "duration_seconds": record["duration_seconds"],
                    "provider": "none",
                    "model": "none",
                    "model_cost": None,
                    "domain_review": "pending",
                    "host_validation": "unverified",
                }
            )
    write_json(
        ROOT / "evals/offline-results.json",
        {
            "checked_date": "2026-12-30",
            "mode": "deterministic",
            "scope": "normal fixture arithmetic, evidence and structurally reopened artifacts; difficult cases separately in pytest",
            "code_sha256": {
                p.name: digest(p) for p in sorted((ROOT / "src/banking_agents").glob("*.py"))
            },
            "results": observations,
        },
    )
    print(
        f"{len(IMPLEMENTED)} independent normal-fixture evaluations passed; no live model, host or domain acceptance implied."
    )


if __name__ == "__main__":
    main()
