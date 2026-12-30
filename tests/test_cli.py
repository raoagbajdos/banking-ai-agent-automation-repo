import json
import sys
from importlib.metadata import version
from pathlib import Path

import pytest

from banking_agents import __version__
from banking_agents.cli import main
from banking_agents.discovery import capability_report, implemented_ids
from banking_agents.registry import catalogue

ROOT = Path(__file__).resolve().parents[1]


def test_inventory_distinguishes_implemented_from_specifications(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["banking-agent", "--root", str(ROOT), "list", "--json"])
    main()
    rows = json.loads(capsys.readouterr().out)
    assert len(rows) == len(catalogue(ROOT)["use_cases"])
    assert {r["id"] for r in rows if r["status"] == "deterministic-demo"} == set(
        implemented_ids(ROOT)
    )
    assert next(row for row in rows if row["id"] == "100")["status"] == "catalogue-only"


def test_doctor_reports_capabilities_without_claiming_cloud_readiness(monkeypatch, capsys):
    monkeypatch.setenv("BANKING_API_KEY", "private-test-value-must-not-be-printed")
    monkeypatch.setattr(sys, "argv", ["banking-agent", "--root", str(ROOT), "doctor", "--json"])
    main()
    output = capsys.readouterr().out
    report = json.loads(output)
    assert report["deterministic_demos"] == len(implemented_ids(ROOT))
    assert report["live_model_adapter"] == "not-implemented"
    assert "unverified" in report["foundry"] and "unverified" in report["aws_agentcore"]
    assert "private-test-value" not in output


def test_doctor_rejects_missing_checkout(tmp_path):
    with pytest.raises(ValueError, match="Source checkout not found"):
        capability_report(tmp_path)


def test_distribution_and_local_launcher_versions_match_source():
    assert version("banking-agent-kit") == __version__
    assert json.loads((ROOT / "packages/cli/package.json").read_text())["version"] == __version__
