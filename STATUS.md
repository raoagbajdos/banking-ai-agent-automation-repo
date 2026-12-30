# Actual status

Started 2026-12-30. This is an implementation in progress, not a release of 100 runnable agents.
Current source/package preview: **0.2.0**. The repository/documentation refresh is complete;
the remaining product milestones below are unchanged.

| Dimension | Observed state |
| --- | --- |
| Catalogue | 100 supplied specifications; ten departments |
| Implementation | Ten P0 deterministic demos implemented; remaining 90 catalogue-only |
| Offline validation | 128 Python tests; ten own-fixture and isolated ZIP runs passed |
| Live model evaluations | 0 |
| Domain review | Pending; no banking specialist supplied |
| Host integration | No tenant/cloud/developer-host installation exercised |
| First-use observation | No non-engineer tester available; ten-minute target unmeasured |

## 0.2.0 repository and documentation verification

- `make check`: Ruff 0.17.8 lint and formatting passed; 23 generated schemas match typed sources;
  links/images resolve across 108 maintained Markdown files; **128 Python tests and 4 Node tests passed**;
  all 100 catalogue IDs and ten workflow packages validate.
- `uv run python scripts/evaluate.py` and `scripts/smoke_exports.py`: ten independent fixture
  evaluations and ten isolated standalone ZIP executions passed after the cleanup.
- `uv run python scripts/check_npx.py`: private local tarball, empty isolated npm cache and
  `npx --offline` produced inventory and the actual credit DOCX from outside the checkout.
  Node v24.1.0/npm 11.9.0; no registry publication. See `evals/npx-results.json`.
- Browser checks passed on the corrected current catalogue. Five real captures and their
  source/image hashes are committed under `docs/screenshots/`.
- `uv build` produced 0.2.0 source/wheel distributions. `scripts/check_wheel.py` installed the
  wheel non-editably in a fresh environment with locked cached dependencies; module CLI,
  inventory and independent credit metrics passed using explicit checkout resources.
- Design material moved to `docs/design/`; **23 original files are byte-for-byte preserved**.
  Existing `exports/0.1.0` archives remain unchanged; new builds stay under ignored `dist/`.
- Guides cover use, extension, Copilot, Foundry, AgentCore, Teams and private local npx.
  The Foundry skill check found `azd` missing; no cloud command or tenant action followed.

The CI definition includes quality checks and Python 3.10/3.12 jobs; it has not run on GitHub.
No cloud SDK, hosted agent, Teams publication, Copilot installation or live model is verified.

Implemented IDs: **001, 008, 012, 021, 022, 027, 031, 032, 033, 091**.
Each has its own input/output contract, normal/difficult fixture, independent expected metrics,
business rules, package instructions and actual generated artifacts under `examples/outputs/<id>`.
DOCX, XLSX, PPTX and HTML formats follow each task. Credit memo 032 correctly reports partial
because its requested PDF has no configured converter; editable DOCX and JSON are available.

## Preserved 0.1.0 engineering observations

These record the earlier milestone; current source verification is above.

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
