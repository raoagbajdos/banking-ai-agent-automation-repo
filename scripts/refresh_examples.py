"""Regenerate actual synthetic outputs and explicitly labelled native-content HTML previews."""

import shutil
import tempfile
from pathlib import Path

from banking_agents.common import write_json
from banking_agents.discovery import implemented_ids
from banking_agents.previews import artifact_preview
from banking_agents.registry import package
from banking_agents.runner import run

ROOT = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix="banking-example-build-") as temp:
    for wid in implemented_ids(ROOT):
        pkg = package(ROOT, wid)
        out = Path(temp) / wid
        result = run(ROOT, wid, pkg / "examples/input.json", out, mode="deterministic")
        target = ROOT / "examples/outputs" / wid
        target.mkdir(parents=True, exist_ok=True)
        for source in out.iterdir():
            shutil.copyfile(source, target / source.name)
        write_json(pkg / "examples/expected-output.json", result.model_dump())
        if wid in ["081", "085", "090", "101", "102", "103", "104"]:
            native = target / ("draft.pptx" if wid in ["085", "090", "104"] else "draft.xlsx")
            artifact_preview(
                native,
                ROOT / "examples/previews" / f"{wid}.html",
                brand_path=ROOT / "branding/default.json",
            )
    # The same liquidity example is deliberately generated with a fictional custom brand.
    pkg = package(ROOT, "081")
    out = Path(temp) / "081-fictional"
    result = run(
        ROOT,
        "081",
        pkg / "examples/input.json",
        out,
        mode="deterministic",
        brand_path=ROOT / "branding/fictional.json",
    )
    target = ROOT / "examples/branded/081-fictional"
    target.mkdir(parents=True, exist_ok=True)
    for source in out.iterdir():
        shutil.copyfile(source, target / source.name)
    artifact_preview(
        target / "draft.xlsx",
        ROOT / "examples/previews/081-fictional.html",
        brand_path=ROOT / "branding/fictional.json",
    )
print(
    "Actual default outputs refreshed for every implementation, plus fictional liquidity output and labelled HTML previews."
)
