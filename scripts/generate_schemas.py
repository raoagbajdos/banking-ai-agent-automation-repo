"""Regenerate derived contracts from typed sources; --check never writes files."""

import argparse
import json
from pathlib import Path

from pydantic import TypeAdapter

from banking_agents.contracts import Evidence, Result, RunEvent, RunRecord
from banking_agents.input_registry import ALL_INPUTS
from banking_agents.registry import package

ROOT = Path(__file__).resolve().parents[1]


def generated_schemas(root: Path) -> dict[Path, dict]:
    schemas = {
        root / f"schemas/{name}.schema.json": TypeAdapter(model).json_schema()
        for name, model in [
            ("result", Result),
            ("evidence", Evidence),
            ("run", RunRecord),
            ("run-event", RunEvent),
        ]
    }
    for workflow_id, model in ALL_INPUTS.items():
        schemas[package(root, workflow_id) / "input.schema.json"] = model.model_json_schema()
    for manifest in (root / "agents").glob("*/*/agent.yaml"):
        schemas[manifest.parent / "output.schema.json"] = schemas[
            root / "schemas/result.schema.json"
        ]
    return schemas


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    mismatches = []
    schemas = generated_schemas(ROOT)
    for path, schema in schemas.items():
        payload = json.dumps(schema, indent=2) + "\n"
        if args.check:
            if not path.is_file() or path.read_text() != payload:
                mismatches.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(payload)
    if mismatches:
        parser.exit(
            1,
            "Generated schemas differ; run scripts/generate_schemas.py:\n"
            + "\n".join(mismatches)
            + "\n",
        )
    print(
        f"{len(schemas)} generated schemas {'match typed sources' if args.check else 'written'}; hand-authored contracts preserved."
    )


if __name__ == "__main__":
    main()
