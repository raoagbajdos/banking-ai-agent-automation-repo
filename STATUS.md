# Actual status

Started 2026-12-30. This is an implementation in progress, not a release of 100 runnable agents.
Current source/package preview: **0.3.0**. Treasury/trading implementation is complete;
local verification is complete. Delivery branch: `feat/treasury-trading-templates-branding`.

| Dimension | Observed state |
| --- | --- |
| Catalogue | 104 specifications; 11 departments; ordered original 100 identities preserved |
| Implementation | 18 deterministic demos; 86 catalogue-only specifications |
| Native documents | 33 editable masters, 18 field dictionaries, completed own-fixture examples |
| Offline validation | 232 Python tests, 4 Node tests, 18 normal-fixture evaluations; 22 isolated ZIP/brand runs |
| Live model evaluations | 0 provider/model combinations |
| Domain review | Pending; no banking specialist supplied |
| Host integration | 0 tenant/cloud/developer-host installations exercised |
| First-use observation | No non-engineer tester available; ten-minute target unmeasured |

## 0.3.0 treasury/trading verification

Implemented **081, 082, 085, 090, 101, 102, 103, 104**, alongside the original ten P0 demos.
New trading entries are P1; existing 090 remains P2. Priority and implementation status are separate.
The [task guide](docs/guides/treasury-trading.md) contains input contracts, output links and exact commands.

- All 18 normal fixtures passed independent metric evaluation, with hashes and observed durations
  in `evals/offline-results.json`. Synthetic snapshots are supplied records, not invented upstream runs.
- Native DOCX/XLSX/PPTX files reopened, workbook formula caches checked and editable tables/charts
  inspected structurally. Blank masters preserve missing values as unavailable rather than zero.
- Default and fictional profiles produce identical financial results for every implemented workflow.
  Tests cover long names, absent optional logos, path traversal and text/HTML/formula escaping.
- Eleven actual local screenshots captured with Chrome/Playwright and macOS Quick Look. Four new
  document images are explicitly labelled HTML views parsed from native contents. Source and image
  hashes, parser version, viewport and source slide are recorded in `docs/screenshots/capture.json`.
- Representative liquidity, P&L, committee-slide, branding and catalogue images inspected for clipping
  and readability. This is not full native Office pagination/font acceptance or external recalculation.
- `make check`: Ruff lint/format, local Markdown links/images, **232 Python tests**, **4 Node tests**,
  39 generated schemas and all 104 catalogue IDs / 18 packages passed.
- `scripts/smoke_exports.py`: **22 isolated runs passed** with only documented Office libraries:
  all 18 default ZIPs, custom-brand ZIPs for 081/101, and explicit standalone brand overrides for
  those two default ZIPs. Native masters, dictionaries, branding, LICENSE and NOTICE are present.
- `scripts/check_npx.py`: private 0.3.0 tarball passed actual offline npx inventory and credit output
  checks outside the checkout, with an empty npm cache. Nothing was published to npm.
- `uv build`: 0.3.0 source distribution and wheel built. `scripts/check_wheel.py` installed the
  wheel non-editably in a new environment with locked cached dependencies; inventory showed 18
  implementations and the credit fixture passed independent expected metrics. Resource root stays
  explicit (`--root`); resources are not silently assumed to be bundled in the wheel.
- Selected credential/unsafe-path scan passed on staged project files. Original user-provided
  untracked root design copies remain untouched and outside the feature commits.

- Built 20 versioned ZIPs under `exports/0.3.0`: source, catalogue and 18 standalone skills.
  All checksums, ZIP integrity and safe entry paths passed. Extracted source installed offline
  into a fresh environment, validated 104 IDs / 18 packages and independently produced liquidity
  80 and P&L residual 5 with fictional branding. Original checkout imports were excluded.
  See `evals/release-results-0.3.0.json`; this developer check is not a non-engineer timing study.

Limits: credit memo 032 remains partial because requested PDF conversion is unavailable. Native
files remain usable. No new Copilot, Foundry, AWS, Teams or MCP integration is claimed. Platform
guides and local private npx remain honest extension routes; no npm publication occurred.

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

Historical 0.2.0 implemented IDs: **001, 008, 012, 021, 022, 027, 031, 032, 033, 091**.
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
remains pending. C remains unimplemented; D now includes the eight-workflow engineering batch above. E has community documentation, local builds,
versioned assets and clean-source checks; full release acceptance and public publication remain incomplete.

Next actionable work: complete document layout/recalculation review, then milestone C's narrow
shared API/MCP tools and explicit Foundry/AWS capabilities. The current MCP SDK documentation
requires Python 3.11+; choose a separately tested extension runtime rather than assuming the
Python 3.10 demonstration environment supports it. Continue the remaining 90 in batches of ten
after establishing extension contracts; do not reclassify specifications as implementations.
No Microsoft/AWS credentials, target tenant or publication target have been supplied.
