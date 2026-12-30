"""Static, no-key browsing of catalogue specifications and actual checked outputs."""

import html
import json
import shutil
from pathlib import Path

from . import __version__
from .branding import brand_footer, css_brand, load_brand
from .common import WorkflowError, read_json
from .registry import catalogue, package

STYLE = """
:root{font:16px/1.6 system-ui,sans-serif;color:#183245;background:#f5f7f9}
*{box-sizing:border-box}body{margin:0}a{color:#075886}main,header,footer{max-width:1180px;margin:auto;padding:30px}
header{padding-top:55px}header small{font-weight:700;letter-spacing:.18em;color:#437780}
h1{font-size:clamp(2rem,4vw,3.8rem);line-height:1.1;margin:18px 0}h2{line-height:1.25}p{max-width:75ch}
.intro{font-size:1.2rem;color:#455e6b}.badge{display:inline-block;font-size:.8rem;border:1px solid #cad9dd;border-radius:4px;padding:3px 8px;margin:4px 5px 4px 0;background:#edf5f6}
.filters{display:grid;grid-template-columns:2fr repeat(5,1fr);gap:12px;margin:25px 0}input,select{font:inherit;padding:10px;border:1px solid #a7bbc6;border-radius:4px;width:100%;background:white}
label{font-size:.8rem;font-weight:650}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}.card,section{background:white;border:1px solid #dbe4e9;padding:24px;border-radius:8px}.card h2{font-size:1.2rem;margin-top:10px}.card p{font-size:.95rem;color:#45606e}.card a{font-weight:650}section{margin-bottom:20px}
.notice{background:#e5f0f3;padding:16px;border-left:4px solid #187584}pre{overflow:auto;background:#142e3f;color:#e1eff6;padding:20px;border-radius:6px;font-size:.85rem;max-height:440px}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:10px;border-bottom:1px solid #dbe4e9}footer{color:#536b78}button{font:inherit;cursor:pointer}code{overflow-wrap:anywhere}[hidden]{display:none!important}@media(max-width:900px){.filters{grid-template-columns:1fr 1fr}}@media(max-width:500px){.filters{grid-template-columns:1fr}main,header{padding:20px}}
"""


def shell(title, body, brand=None):
    brand = brand or load_brand()
    logo = (
        '<img src="brand-assets/logo.png" width="100" alt="Organisation logo">'
        if brand.get("_logo_path")
        else ""
    )
    body = (
        '<div style="max-width:1180px;margin:20px auto;padding:0 30px;overflow-wrap:anywhere">'
        + logo
        + "<strong> "
        + html.escape(brand["display_name"])
        + "</strong></div>"
        + body
    )
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'
        + html.escape(title)
        + "</title><style>"
        + STYLE
        + css_brand(brand)
        + "</style></head><body>"
        + body
        + "<footer>"
        + html.escape(brand_footer(brand))
        + " · Banking Agent Kit · Original synthetic examples · Human review required</footer></body></html>"
    )


def build_site(root: Path, destination: Path, brand_path=None):
    brand = load_brand(brand_path, root)
    if destination.exists():
        raise WorkflowError("Site destination exists; choose a new directory")
    destination.mkdir(parents=True)
    if brand.get("_logo_path"):
        (destination / "brand-assets").mkdir()
        shutil.copyfile(brand["_logo_path"], destination / "brand-assets/logo.png")
    rows = catalogue(root)["use_cases"]
    records = []
    for row in rows:
        workflow_id = row["id"]
        try:
            pkg = package(root, workflow_id)
        except WorkflowError:
            pkg = None
        output_path = root / "examples/outputs" / workflow_id
        has_run = pkg is not None and (output_path / "result.json").exists()
        result = read_json(output_path / "result.json") if has_run else None
        record = {
            **row,
            "maturity": "deterministic-demo" if has_run else "catalogue-only",
            "host": "Local Python" if has_run else "Unverified",
            "input_format": ("JSON, CSV" if workflow_id == "032" else "JSON")
            if has_run
            else "; ".join(row["inputs"]),
            "output_format": ", ".join(
                sorted({artifact["format"] for artifact in result["artifacts"]} | {"json"})
            )
            if result
            else ", ".join(o["format"] for o in row["outputs"]),
        }
        records.append(record)
        esc = html.escape
        body = f'<header><a href="index.html">← All workflows</a><p><small>{esc(row["department"])} / {workflow_id}</small></p><h1>{esc(row["name"])}</h1><span class="badge">{record["maturity"]}</span><span class="badge">Domain review pending</span><span class="badge">Host unverified</span></header><main>'
        body += f'<section><h2>Business purpose</h2><p>{esc(row["name"])} supports review of {esc(", ".join(row["inputs"]))}.</p><p class="notice">{esc(row["human_review_boundary"])}</p></section>'
        if has_run:
            data = read_json(pkg / "examples/input.json")
            target = destination / "examples" / workflow_id
            target.parent.mkdir(exist_ok=True)
            shutil.copytree(output_path, target)
            body += (
                "<section><h2>Actual synthetic example output</h2><p>Produced by the deterministic runner from the input below. No live model ran. Status: <strong>"
                + esc(result["status"])
                + "</strong>.</p><ul>"
            )
            for filename in sorted(target.iterdir()):
                body += f'<li><a href="examples/{workflow_id}/{esc(filename.name)}" download>{esc(filename.name)}</a></li>'
            body += "</ul><table><tr><th>Computed measure</th><th>Value</th></tr>"
            for metric in result["metrics"]:
                body += f"<tr><td>{esc(metric['name'])}</td><td>{esc(str(metric['value']))} {esc(metric['unit'])}</td></tr>"
            body += (
                "</table></section><section><h2>Sample input</h2><pre>"
                + esc(json.dumps(data, indent=2))
                + "</pre></section>"
            )
            body += (
                "<section><h2>Requirements and limitations</h2><p>Local execution requires Python 3.10+ and uv with locked dependencies. No key or cloud account required.</p><ul>"
                + "".join("<li>" + esc(t) + "</li>" for t in result["limitations"])
                + "</ul></section>"
            )
            body += f"<section><h2>Installation routes</h2><p>Local synthetic demonstration:</p><pre>uv sync --locked\nuv run banking-agent demo {workflow_id} --mode deterministic --output runs/{workflow_id}</pre><p>Personal skill ZIP: build with <code>uv run banking-agent export-skill {workflow_id} --output dist/{workflow_id}.zip</code>. Check Premium, personal upload availability and Information Barriers restrictions before attempting installation. No tenant installation has been tested. No plugin or Copilot Studio solution is available.</p></section>"
            archive = root / "exports" / __version__ / "skills" / f"{workflow_id}-{row['slug']}.zip"
            if archive.is_file():
                downloads = destination / "downloads"
                downloads.mkdir(exist_ok=True)
                shutil.copyfile(archive, downloads / archive.name)
                body += f'<section><h2>Personal skill download</h2><p><a href="downloads/{esc(archive.name)}" download>Download standalone ZIP — host installation unverified</a></p><p>Download is available for inspection. Tenant eligibility and installation remain separate checks.</p></section>'
        else:
            body += (
                "<section><h2>Sample input and output</h2><p>This entry is a specification only. There is no executed sample or installable workflow. Expected inputs: "
                + esc(", ".join(row["inputs"]))
                + ". Proposed deliverables: "
                + esc(", ".join(o["name"] + " (" + o["format"] + ")" for o in row["outputs"]))
                + ".</p></section><section><h2>Requirements, limitations and installation</h2><p>Implementation, original fixture, output contract, evaluation and domain review are still required. No installation route is available for this entry.</p></section>"
            )
        body += f"<section><h2>Starter request</h2><p>Help me with {esc(row['name'].lower())} using my authorised source records. Produce an editable draft with evidence and unresolved issues for review.</p></section><section><h2>Extension details</h2><p>Proposed business tools: {esc(', '.join(row['tools']))}. Retrieval only when needed: {esc(', '.join(row['retrieval_sources']))}. API, MCP and cloud routes remain independently unverified.</p></section></main>"
        (destination / f"{workflow_id}.html").write_text(shell(row["name"], body, brand))

    def options(values):
        return "".join(
            f'<option value="{html.escape(v)}">{html.escape(v)}</option>'
            for v in sorted(set(values))
        )

    total_count = len(rows)
    demo_count = sum(r["maturity"] == "deterministic-demo" for r in records)
    body = f'<header><small>BANKING AGENT KIT / OPEN SOURCE REFERENCE DEMONSTRATIONS</small><h1>Start with a banking task.<br>Leave with an editable draft.</h1><p class="intro">Explore {total_count} workflow specifications. Try {demo_count} original synthetic demonstrations, inspect their evidence and adapt the business rules to your organisation.</p><div><span class="badge">{total_count} specified</span><span class="badge">{demo_count} deterministic demos</span><span class="badge">0 live models evaluated</span><span class="badge">0 hosts verified</span></div><p class="notice">Demonstrations support calculation and document review. Domain review is pending. They make no credit decision, filing, ledger posting or client commitment.</p></header><main><div class="filters"><label>Task search<input id="search" type="search" placeholder="Try credit memo, reconciliation or KYC"></label>'
    for key, label, vals in [
        ("department", "Department", [r["department"] for r in records]),
        ("input_format", "Input", ["JSON", "CSV", "documents"]),
        ("output_format", "Output", ["docx", "xlsx", "pptx", "pdf", "html", "json"]),
        ("maturity", "Maturity", ["catalogue-only", "deterministic-demo"]),
        ("host", "Exercised host", ["Local Python", "Unverified"]),
    ]:
        body += f'<label>{label}<select id="{key}"><option value="">All</option>{options(vals)}</select></label>'
    body += (
        '</div><p id="count" role="status"></p><div id="cards" class="grid"></div><noscript><p>Search requires JavaScript. Every workflow page remains available:</p><ul>'
        + "".join(
            f'<li><a href="{r["id"]}.html">{html.escape(r["name"])}</a></li>' for r in records
        )
        + "</ul></noscript></main>"
    )
    payload = json.dumps(records, ensure_ascii=False).replace("<", "\\u003c")
    body += (
        '<script id="catalogue-data" type="application/json">'
        + payload
        + '</script><script src="catalogue.js"></script>'
    )
    (destination / "index.html").write_text(
        shell("Banking Agent Kit — task catalogue", body, brand)
    )
    shutil.copyfile(root / "catalogue/catalogue.js", destination / "catalogue.js")
    return destination / "index.html"
