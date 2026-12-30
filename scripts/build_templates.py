"""Build useful native blank masters from shared definitions; never claim masters drive the runner."""

import copy
import json
import tempfile
from pathlib import Path

from banking_agents.artifacts import render_docx, render_pptx, render_xlsx
from banking_agents.branding import load_brand
from banking_agents.common import read_json, write_json
from banking_agents.contracts import Entry
from banking_agents.registry import catalogue, package
from banking_agents.runner import run

ROOT = Path(__file__).resolve().parents[1]


def fields(node, pointer=""):
    if isinstance(node, dict):
        for key, value in node.items():
            yield from fields(value, pointer + "/" + key)
    elif isinstance(node, list):
        if node:
            yield from fields(node[0], pointer + "/<index>")
    else:
        yield pointer, type(node).__name__


def main():
    brand = load_brand(ROOT / "branding/brand.example.json")
    index = [
        "# Editable template gallery",
        "",
        "All masters are native editable Office files. They are **manual working templates**, not files loaded by the runner. Python renderers and package Markdown/typed definitions control future generated outputs. Each template contains section, formula/schedule, source and reviewer structure, with unknown numeric fields left blank/unavailable. No macro or network dependency.",
        "",
        "[Branding](../branding/README.md) · [Usage](../docs/quickstart.md) · [Treasury and trading](../docs/guides/treasury-trading.md)",
        "",
        "| ID / task | Native editable master | Field dictionary | Completed synthetic example |",
        "| --- | --- | --- | --- |",
    ]
    rows = [
        r
        for r in catalogue(ROOT)["use_cases"]
        if r["implementation_status"] == "deterministic-demo"
    ]
    with tempfile.TemporaryDirectory(prefix="banking-templates-") as t:
        for item in rows:
            wid = item["id"]
            pkg = package(ROOT, wid)
            data = read_json(pkg / "examples/input.json")
            result = run(
                ROOT, wid, pkg / "examples/input.json", Path(t) / wid, mode="deterministic"
            )
            blank = copy.deepcopy(result)
            blank.subject = "{{entity_or_desk}}"
            blank.artifacts = []
            for m in blank.metrics:
                m.value = None
                m.status = "unavailable"
                m.reason = "Complete validated input fields"
            for c in blank.checks:
                c.status = "unavailable"
                c.detail = "Complete sources and reviewer checks before use"
            for e in blank.evidence:
                e.source_id = "{{source_id}}"
                e.document = "{{source_document}}"
                e.locator = "{{source_locator}}"
                e.version = "{{source_version}}"
            blank.entries = [
                Entry(
                    category=category,
                    item="{{item}}",
                    detail="{{Complete this section using attributed sources; preserve unavailable facts}}",
                    source_ids=["{{source_id}}"],
                )
                for category in dict.fromkeys(e.category for e in result.entries)
            ]
            for table in blank.tables:
                for row in table.rows:
                    row.values = [
                        None
                        if i in table.numeric_columns
                        else "{{" + table.columns[i].lower().replace(" ", "_") + "}}"
                        for i, _ in enumerate(row.values)
                    ]
                    row.source_ids = ["{{source_id}}"]
            blank.limitations = [
                "BLANK WORKING TEMPLATE — replace text placeholders, supply explicit inputs and sources, recalculate and obtain review.",
                "Missing amounts are unavailable, never inferred zero. Native edits do not change future generated outputs.",
                "Prepared by {{prepared_by}}; reviewer {{reviewer}}; report date {{report_date}}; reference {{reference_number}}.",
                "No banking decision, transaction or external communication authorised.",
            ]
            context = {
                **data,
                "as_of": "{{report_date}}",
                "prepared_by": "{{prepared_by}}",
                "reviewer": "{{reviewer}}",
                "reference_number": "{{reference_number}}",
            }
            manifest = json.loads((pkg / "agent.yaml").read_text())
            native = {}
            outline = (pkg / manifest["template"]).read_text()
            for fmt in manifest["outputs"]:
                if fmt not in ("docx", "xlsx", "pptx"):
                    continue
                target = pkg / "assets" / ("template." + fmt)
                if fmt == "xlsx":
                    render_xlsx(blank, context, target, brand=brand, template_mode=True)
                elif fmt == "pptx":
                    render_pptx(
                        blank,
                        context,
                        outline,
                        item["name"] + " — blank working master",
                        target,
                        brand=brand,
                        template_mode=True,
                    )
                else:
                    render_docx(
                        blank,
                        context,
                        outline,
                        item["name"] + " — blank working master",
                        target,
                        brand=brand,
                    )
                native[fmt] = "assets/" + target.name
                example = ("credit-memo." if wid == "032" else "draft.") + fmt
                index.append(
                    f"| {wid} {item['name']} | [{fmt.upper()}](../{target.relative_to(ROOT)}) | [Fields](../{(pkg / 'assets/fields.md').relative_to(ROOT)}) | [Example](../examples/outputs/{wid}/{example}) |"
                )
            lines = [
                "# Field dictionary — " + item["name"],
                "",
                "Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.",
                "",
                "## User-supplied input fields",
                "",
                "| JSON pointer (first list item represents every item) | Type | Responsibility |",
                "| --- | --- | --- |",
            ]
            for pointer, kind in fields(data):
                lines.append(
                    f"| `{pointer}` | {kind} | Supply/confirm value and supporting source; null means unavailable |"
                )
            lines += [
                "",
                "## Calculated fields",
                "",
                "| Result | Units | Definition |",
                "| --- | --- | --- |",
            ]
            for m in result.metrics:
                lines.append(f"| `{m.name}` | {m.unit} | {m.formula} |")
            lines += [
                "",
                "## Optional and reviewer fields",
                "",
                "Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.",
                "",
                "## Branding",
                "",
                "Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.",
            ]
            (pkg / "assets/fields.md").write_text("\n".join(lines) + "\n")
            manifest["native_templates"] = native
            manifest["field_dictionary"] = "assets/fields.md"
            write_json(pkg / "agent.yaml", manifest)
    (ROOT / "templates").mkdir(exist_ok=True)
    (ROOT / "templates/README.md").write_text("\n".join(index) + "\n")
    print(
        f"Native template/field dictionaries generated for {len(rows)} workflows; no native-master loading or recalculation claim."
    )


if __name__ == "__main__":
    main()
