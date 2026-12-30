# Actual status

Started 2026-12-30. This is an implementation in progress, not a release of 100 runnable agents.

| Dimension | Observed state |
| --- | --- |
| Catalogue | 100 supplied specifications; ten departments |
| Implementation | Ten P0 deterministic demos implemented; remaining 90 catalogue-only |
| Offline validation | Ten own-fixture runs and isolated ZIP runs passed; latest pytest evidence below |
| Live model evaluations | 0 |
| Domain review | Pending; no banking specialist supplied |
| Host integration | No tenant/cloud/developer-host installation exercised |
| First-use observation | No non-engineer tester available; ten-minute target unmeasured |

Implemented IDs: **001, 008, 012, 021, 022, 027, 031, 032, 033, 091**.
Each has its own input/output contract, normal/difficult fixture, independent expected metrics,
business rules, package instructions and actual generated artifacts under `examples/outputs/<id>`.
DOCX, XLSX, PPTX and HTML formats follow each task. Credit memo 032 correctly reports partial
because its requested PDF has no configured converter; editable DOCX and JSON are available.

Verified observations:

- `uv run banking-agent validate`: 100 IDs, ten groups, ten complete source packages.
- `uv run pytest -q`: **123 passed**, including nested portable-validator parity, manifest function validation and renderer timeout/failure cases.
- `uv run python scripts/evaluate.py`: ten independent normal-fixture evaluations passed; code/fixture hashes, metrics, formats and observed durations in `evals/offline-results.json`.
- `uv run python scripts/smoke_exports.py`: ten extracted ZIPs ran with only documented Office libraries, outside the checkout; Pydantic/jsonschema absent. Results in `evals/standalone-results.json`.
- `uv run --group browser python scripts/check_browser.py`: Chrome 159.0.8154.113, Playwright 1.66.1; task search, five filters, 100 cards, mobile width, download link and JavaScript error checks passed.
- `uv build`: source distribution and wheel built locally.
- Corrected source archive (snapshot `97a1a3e`) extracted into a fresh directory and produced the independently checked credit memo using a new virtual environment and cached dependencies with `--offline`; source validation passed there. See `evals/release-results.json`.
- Twelve versioned ZIPs passed checksum and archive-integrity checks: source, catalogue and ten standalone skills under `exports/0.1.0`. No package or public-site publication.
- Word examples and all six workbooks produced Quick Look thumbnails. Representative Word first pages inspected; spreadsheet previews cropped. PowerPoint Quick Look timed out after 45 seconds. Full visual acceptance remains pending, as does external workbook recalculation.

Milestone A is an implemented engineering slice. Milestone B's ten local demonstrations,
catalogue and exporter are implemented and locally checked; tenant/domain/non-engineer acceptance
remains pending. C and D are unimplemented. E has community documentation, local builds,
versioned assets and clean-source checks; full release acceptance and public publication remain incomplete.

Next actionable work: complete document layout/recalculation review, then milestone C's narrow
shared API/MCP tools and explicit Foundry/AWS capabilities. The current MCP SDK documentation
requires Python 3.11+; choose a separately tested extension runtime rather than assuming the
Python 3.10 demonstration environment supports it. Continue the remaining 90 in batches of ten
after establishing extension contracts; do not reclassify specifications as implementations.
No Microsoft/AWS credentials, target tenant or publication target have been supplied.
