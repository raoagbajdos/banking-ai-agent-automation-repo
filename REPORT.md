# Engineering report

## 0.3.0 treasury/trading, templates and branding — 2026-12-30

The original ordered catalogue remains an immutable baseline. Schema version 2.0 permits
validated additive entries and truthful department counts. The new Trading & desk support
collection uses previously unused 101–104 at P1; 081/082/085/090 retain original identities,
department and priorities. Observed coverage is 104 specifications, 18 deterministic demos,
86 specifications without implementations, zero live evaluations and zero host installations.

Typed `market_inputs.py` contracts feed shared result/evidence contracts and bounded standard-library
`treasury.py`/`trading.py` functions. Decimal arithmetic owns the calculations. Liquidity excludes
already included flows and facilities; FX is linear cash-flow translation only; trading reconciles
approved components and explicitly defined revisions. Execution costs use side signs, quantity
weighted VWAP, benchmark-notional weighted aggregation and separately reported fees. Unsupported
instruments, mismatched scope and missing/stale inputs fail or remain explicit exceptions.

All 18 implementations now have native blank masters, useful sections/schedules and field
dictionaries (33 DOCX/XLSX/PPTX masters total). The completed examples are actual runner outputs.
The Python renderer and bundled Markdown remain canonical: editing an Office master is a manual
customization and does not change later generated documents. Formula caches were independently
checked; Excel/LibreOffice recalculation and full native layout review remain unverified.

Branding is a strict local JSON contract with bounded local PNGs, colour/text validation and
font fallback. It is applied in shared renderers, separate credit rendering, HTML/site and
portable execution. No runtime model/schema library was added to the exported closure. ZIPs
bundle selected branding/logo, native masters, field dictionaries, runtime modules, LICENSE and
NOTICE. Branding changes preserve metrics/evidence/review state, with profile identity recorded
in observable run versions. No private chain-of-thought is stored.

Actual native-file contents are parsed into explicitly labelled HTML previews when native Office
rendering is unavailable. New capture metadata records source hashes, parser/tool versions,
viewport and slide number. The Word first page uses native macOS Quick Look. Representative
images were visually inspected; these are not invented cloud/tenant screenshots.

Sources: official python-pptx chart, XlsxWriter formula and python-docx style documentation,
checked 2026-12-30 and linked in [sources](docs/sources.md). Locked runtime versions remain
python-pptx 1.0.2, XlsxWriter 3.3.7, python-docx 1.2.0 and openpyxl 3.1.5. No cloud API changed.
Remaining gaps: human domain review, live model/host execution, full Office layout/recalculation,
PDF converter, observed non-engineer onboarding and the remaining 86 distinct implementations.
Validation: `make check` passed 232 Python and four Node tests, Ruff, 39 generated schemas,
local documentation links and 104-ID/18-package validation. All 18 independent fixture evaluations
and 22 isolated portable/branding executions passed. Actual offline private npx execution and a
clean non-editable 0.3.0 wheel install passed. Eleven screenshots have current provenance. The
selected credential/path scan passed. A difficult-fixture check exposed partial results absent
from the separate checks register; source-linked warnings were added and the full suite rerun.
Versioned 0.3.0 assets include source, catalogue and 18 standalone skills. All 20 ZIPs passed
checksum/integrity/path checks. Clean extracted source produced independent default treasury
and fictional-brand trading metrics in a fresh offline environment and passed catalogue/package
validation, with no original checkout import. The release scan covers maintained tracked files;
pre-existing untracked root design copies remain untouched and outside feature commits.
The feature branch is for engineering review, not a claim of production approval.


## Provenance and decisions

2026-12-30: the workspace contained the original design/build pack and no Git repository or application.
Initialised local Git to support the requested milestone commits. Preserve the build pack as supplied;
canonical implementation goes beside it. No remote is configured and no publication authorised.

Choose a small Python runner, schema validation, Decimal calculations and editable Office artifacts.
No framework planner, external action connector, remote retrieval or telemetry is required for the first slice.
Do not claim PDF conversion unless a converter actually produces and validates a PDF.

The supplied credit fixture and template are identified as original synthetic material in the build pack.
New code and templates are original contributions. Licence scope excludes dependencies and externally
supplied licensed policies; domain review remains pending.

## Official sources checked 2026-12-30

- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/): strict structured contracts; exact resolved versions recorded by `uv.lock`.
- [python-docx](https://python-docx.readthedocs.io/en/latest/): editable Word generation, version 1.2.0.
- [Agent Skills specification](https://agentskills.io/specification): name/description and bundled resource rules.
- [Microsoft personal skills](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills): root SKILL.md ZIP, Premium prerequisite, Information Barriers restriction, runtime packages only and no authenticated network calls. Documentation access is not installation verification.

## Verification

Milestone A: `uv run pytest -q` — 21 passed. The first run found an evidence-ID ordering
difference; source IDs have set semantics, so assertions now check sets separately while
preserving the independent expected formula/value oracle. No arithmetic oracle was changed.

`uv run banking-agent validate` checked 100 preserved IDs, ten groups and one complete source package.
`uv run banking-agent demo 032 --mode deterministic --output examples/outputs/032` generated
an actual DOCX and evidence/result/run JSON. DOCX reopened with python-docx; table values and
ratio text checked. The requested PDF is explicitly unavailable; result status is partial.
No visual pagination, human domain, extraction-model or host acceptance is inferred from reopening.

Tested locally with Python 3.10.8, uv 0.13.13, Pydantic 2.14.4, python-docx 1.2.0,
jsonschema 4.26.0, PyYAML 6.0.5 and pytest 9.2.0. All transitive versions and hashes are locked.

## Remaining objective

Complete milestones A–E in PLAN.md. Integrations requiring missing accounts stay unverified while
independent local work proceeds. Do not infer domain acceptance, host support or model quality from local tests.

## Milestone B engineering observations

Implemented ten distinct P0 tasks rather than duplicating one prompt. Reconciliation uses
mutually unique signed-amount/date/reference matches; SOP uses pre-selection local scope/date
filters; LC compares explicit fictional terms; meetings preserve objectives/owners; annual reviews
compare consecutive relationship periods; portfolios aggregate same-currency exposures; spreads
map accounts and balance-check; credit reconciles CSV/term sources; covenants apply supplied
cash caps and named adjustments; KYC checks current requirements, fields and expiries.

Other than the credit CSV, inputs are structured synthetic records with JSON-pointer source
locators. No OCR/extraction model or remote retrieval is claimed. Calculation and narrative
evaluation remain separate; narrative is fixed/verbatim and human review is pending.

Refactored result contracts to typed standard-library dataclasses so exported scripts do not
require undocumented host libraries. Pydantic remains the developer input/schema-generation
tool; jsonschema validates local inputs/outputs. The portable entrypoint validates only the
explicit supported JSON Schema subset. Its first export check caught `propertyNames`, which
is used by spreading/KYC contracts; support and rejection tests were added before retrying.
Unknown keywords still fail export. Both validators are checked on nested malformed inputs.

All ten ZIPs then passed isolated local execution with Python 3.10 and only python-docx 1.2.0,
python-pptx 1.0.2, openpyxl 3.1.5 and XlsxWriter 3.3.7 plus their runtime dependencies.
The source checkout, Pydantic and jsonschema were unavailable to those executions.
Archive/root/link/dependency checks do not establish an installed Microsoft skill.

The static site has 100 pages, actual P0 downloads, all six search/filter dimensions and explicit
catalogue-only states. Chrome 159.0.8154.113 with Playwright 1.66.1 exercised filters, search,
mobile horizontal fit, the real DOCX link and JavaScript errors. A non-engineer has not tried it;
the proposed ten-minute journey is still unmeasured.

Artifact review: all eight Word examples and six workbooks produced Quick Look thumbnails.
Credit and LC first-page renderings were inspected. LC table spacing was improved afterward.
The financial-spread thumbnail was cropped, so it does not establish workbook readability.
Quick Look PowerPoint rendering timed out after 45 seconds; structural reopening and slide
shape bounds passed, but visual overflow/font acceptance remains pending. Formula caches are
verified against Decimal results; external recalculation has not been tested. No PDF converter
was configured. These gaps remain visible in `evals/artifact-review.json`.

Additional official sources checked 2026-12-30:

- [Microsoft runtime inventory](https://learn.microsoft.com/en-us/plugins/declarative-agent-skills#available-packages-and-tools): shared personal-skill runtime includes Office libraries. Do not infer package versions or tenant availability.
- [XlsxWriter formulas](https://xlsxwriter.readthedocs.io/working_with_formulas.html): explicit cached values and recalculation behavior. Checked with XlsxWriter 3.3.7.
- [python-pptx quickstart](https://python-pptx.readthedocs.io/en/latest/user/quickstart.html): editable slides and text APIs. Checked with python-pptx 1.0.2.
- [Playwright browsers](https://playwright.dev/python/docs/browsers): installed Chrome channel used for local static-file checks.
- [setup-uv](https://github.com/astral-sh/setup-uv) and [checkout](https://github.com/actions/checkout): offline CI definition pins resolved v7/v6 commit IDs and uv 0.13.13. The workflow has not run on GitHub.
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk): current main documentation requires Python 3.11+ and differs from older SDK interfaces. No MCP transport or SDK is implemented/tested yet; do not fabricate compatibility with the Python 3.10 core environment.

Remaining independent engineering: finish artifact layout/recalculation checks; implement
narrow shared tools and tested API/MCP contracts, then explicit provider extension paths and
the 90 remaining workflows. Cloud/model quality, tenant prerequisites and organisation review
remain unverified without their specific accounts, deployments and reviewers.

Final local P0 suite before the milestone commit: `uv run pytest -q` — **122 passed**;
`uv run banking-agent validate` — 100 IDs, ten departments, ten source packages;
`uv run python scripts/smoke_exports.py` — all ten passed; `uv build` — source distribution
and wheel built. Paid/tenant checks were not run. No live model cost or quality measurements exist.

Post-milestone review found that several manifest capability labels used catalogue slugs
rather than the actual business-function names. Corrected the declarations, added a validator
guard against nonexistent functions and a negative test. This changes package metadata, not
financial formulas or independent expected metrics. Versioned preview assets are regenerated
before being committed so they contain the corrected declarations.

## Local preview assets and final checkpoint

The corrected suite passed **123 tests**; manifest validation still covers all 100 identities
and ten source packages, and all ten extracted skills passed the isolated runner again.
`uv build` produced a source distribution and wheel. `scripts/build_release.py` built twelve
versioned ZIPs under `exports/0.1.0`: source, static catalogue and ten separate personal skills.
All twelve SHA-256 checksums and ZIP integrity checks passed.

The source ZIP is a snapshot of local commit `97a1a3e`. It was extracted into a fresh
directory; `uv run --locked --offline banking-agent demo 032 --mode deterministic --output runs/first`
created a new virtual environment, used the existing uv package cache and produced all four
independent expected credit metrics and the actual Word memo. Validation passed in that extracted
checkout. `evals/release-results.json` records the source hash and observed developer duration.
This is not a cold-cache download test or a non-engineer usability observation.

The versioned catalogue was checked again in Chrome. Its generated personal-skill downloads
remain labelled host-unverified. No tenant/account, paid model, cloud deployment or public
publication was exercised. Git has no remote. The final unsafe-file/selected credential scan
and diff-whitespace check are local engineering checks, not security certification.

This checkpoint delivers the ten P0 deterministic demonstrations; it does not complete the
100-workflow objective. Full Office layout/recalculation and human review remain pending;
the next engineering milestone is the shared extension layer, followed by distinct batches
for the 90 remaining catalogue entries. PLAN and STATUS retain those unfinished obligations.

## Repository and documentation refresh — 0.2.0

Consolidated user-supplied design files and the build pack under `docs/design/`; initial authoring
scripts are historical material there. Updated the validator's baseline path and proved all
23 original design files retain their exact bytes. The 0.1.0 archives remain unchanged.
Current usage has a documentation index and shared guide links from all ten task READMEs.

Added Ruff 0.17.8 formatting/lint rules, editor/newline conventions, Makefile commands,
generated-schema drift checks, local documentation-link checks and expanded offline CI.
Version metadata derives from the Python source; the private launcher version is checked
against it. Formatting, strict zip length checks and explicit slide closure binding clarify
existing invariants without changing banking formulas or independent expected metrics.

Added inventory/capability commands and a module CLI. The dependency-free Node wrapper uses
literal arguments without a shell and is `private: true`. Actual local-tarball `npx --offline`
execution with an empty npm cache, outside the checkout, listed ten demos and produced the
credit memo in a path containing spaces. It requires uv, Python and a trusted checkout and
does not host an agent or grant cloud/tenant permissions.

Added step-by-step usage, extension, developer, Copilot, Foundry, AWS/AgentCore and Teams guides;
official sources; Mermaid diagrams; and five real Chrome/Quick Look screenshots with hashes.
The Foundry skill setup stopped at missing `azd`; no deployment workflow was entered. Cloud
guides describe required integration work without invented SDK calls or verification claims.

Screenshot inspection found the credit card still listed proposed PDF output as available.
Cards/filters now use actual generated formats, with proposals labelled separately. A regression
test verifies DOCX/JSON for 032 while retaining the catalogue's original PDF proposal.

Observed results: `make check` passed with 128 Python tests, 4 Node tests, Ruff lint/format,
23 schema derivatives, 108 maintained Markdown documents and 100 catalogue IDs/ten packages.
Ten fixture evaluations, ten isolated skill ZIP runs and real packed npx execution passed.
Browser search/filter/mobile/download checks passed after the display correction. Node was
v24.1.0/npm 11.9.0; Python 3.10.8 and uv 0.13.13. `uv build` produced 0.2.0 distributions;
the wheel passed fresh non-editable installation and module/inventory/credit checks with an
explicit checkout root. Exact observations are in evals and screenshot capture metadata.

No cloud/tenant access, publication, billable provision, external Teams message or model run
occurred. This completes the requested repository/docs refresh. Full Office layout/recalculation,
domain and host review, the extension layer and the remaining 90 workflows remain open.
