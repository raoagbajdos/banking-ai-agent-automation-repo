# Treasury and trading workflow batch

[Documentation index](../README.md) · [Native templates](../../templates/README.md) · [Branding](../../branding/README.md)

All eight workflows run locally from supplied original synthetic records. Models, live prices,
news subscriptions and cloud keys are unnecessary. Results are drafts for an accountable reviewer;
they do not execute funding, hedging, trading, booking, settlement or distribution actions.

## Pick a task

Run `uv sync --locked` first and use a new output directory for every run.

| ID / purpose | Inputs | Editable files | Exact demonstration command |
| --- | --- | --- | --- |
| 081 Daily liquidity position | Account/entity/currency mappings, timestamped balances, restrictions, signed flows, cutoff, buffers | `draft.xlsx`, `draft.docx` | `uv run banking-agent demo 081 --mode deterministic --output runs/081-01` |
| 082 Cash forecast variance | Named forecast, actuals, approved ID mappings, dates, completeness cutoff, owners | `draft.xlsx`, `draft.docx` | `uv run banking-agent demo 082 --mode deterministic --output runs/082-01` |
| 085 Linear FX scenario brief | Cash-flow exposures, permitted scopes, dated reporting-per-unit rates, explicit shocks | `draft.xlsx`, `draft.pptx` | `uv run banking-agent demo 085 --mode deterministic --output runs/085-01` |
| 090 Treasury committee reporting | Compatible validated snapshots, source/run references, decisions for review, owned actions | `draft.pptx`, `draft.xlsx` | `uv run banking-agent demo 090 --mode deterministic --output runs/090-01` |
| 101 Desk P&L reconciliation | Reported P&L, signed approved components/fees, definitions, dates, residual tolerance | `draft.xlsx`, `draft.docx` | `uv run banking-agent demo 101 --mode deterministic --output runs/101-01` |
| 102 Trade-blotter reconciliation | Two normalised exports, stable trade/revision IDs, lifecycle rule, mapping and tolerances | `draft.xlsx`, `draft.docx` | `uv run banking-agent demo 102 --mode deterministic --output runs/102-01` |
| 103 Execution benchmark comparison | Cash-equity orders/fills, side, supplied benchmark definition/time, fees and freshness rule | `draft.xlsx`, `draft.docx` | `uv run banking-agent demo 103 --mode deterministic --output runs/103-01` |
| 104 Evidence-linked desk briefing | Timestamped observations, attributed comments, event zones, approved P&L/risk snapshots, actions | `draft.docx`, `draft.pptx` | `uv run banking-agent demo 104 --mode deterministic --output runs/104-01` |

Each run also writes `result.json`, `evidence.json` and `run.json`. Find package-level guides,
native masters and completed examples in the [workflow directory](../../agents/README.md) and
[template gallery](../../templates/README.md). The catalogue migration is documented
[separately](../../catalogue/README.md).

## Independent fixture values

- Liquidity: confirmed total 130 less restricted 30 gives available opening cash 100;
  subsequent inflow 30 less outflow 50 gives **80**. Restricted 30 stays separate and an
  undrawn facility of 1000 is excluded. A supplied buffer of 90 gives headroom **−10**.
- FX: EUR 1000 at GBP 0.85/EUR gives **GBP 850**; a supplied +10% rate shock gives **935**, change **85**.
- P&L: reported **125**, components **100 + 30 − 10 = 120**, unexplained residual **5**;
  its absolute amount exceeds the supplied tolerance **2**.
- Execution: buying 100 at 101 against 100, or selling 100 at 99 against 100, gives
  **+100 bps** and **+100 adverse monetary difference** in each case. Fees stay separate.

These are independently specified synthetic oracles, not numbers backfilled from a run.

## Preparation and definitions

Copy a package's complete `examples/` folder and edit its strict input contract. Include
timezone offsets for timestamps, source locators/IDs and stable entity/currency/period scope.
Then add `--input /path/to/your/synthetic/input.json` to its demo command.

Liquidity is account-only and never silently consolidates legal entities or currencies.
Missing/stale balances are unavailable. Earlier/included flows are excluded rather than counted twice.
Forecast variance is actual minus forecast; timing attribution requires the explicit mapping
and source dates, and a full-period variance is unavailable when reporting is incomplete.

FX supports linear cash-flow exposure only, with rates quoted in reporting units per exposure
unit. Gross positive and negative exposures precede permitted within-scope netting. Derivative
notionals are unsupported. Scenario translation is neither a forecast nor a hedge recommendation.

Committee and desk reporting reuse the structured snapshot contract. Every supplied value
includes date/period, entity/currency/units, definition and source/run reference. A synthetic
`source_run` field is a supplier identifier, not proof that another agent executed. Sections
without evidence are unavailable; heterogeneous metrics are not summed.

The blotter lifecycle is **highest integer revision wins; a cancelled highest revision removes
the active trade**. Duplicate revisions remain unresolved, absent values are not zero, and only
explicit mapped stable keys/field tolerances are used. No fuzzy match replaces a missing trade ID.

Execution VWAP is fill-quantity weighted. Adverse difference uses +1 buy/−1 sell signs; positive
means worse versus the supplied benchmark. Aggregate bps use benchmark-notional weights within
one currency. A market VWAP benchmark is a supplied observation, not the engine's execution VWAP.
Full implementation shortfall, opportunity cost and regulatory certification are outside this model.

## Brand, inspect and extend

```sh
uv run banking-agent demo 081 --mode deterministic --brand branding/fictional.json --output runs/081-fictional-01
uv run banking-agent build-site --brand branding/fictional.json --output dist/fictional-treasury
uv run banking-agent export-skill 101 --brand branding/fictional.json --output dist/fictional-pnl.zip
```

See [branding](../../branding/README.md) for your own ignored local profile. The completed
[default liquidity workbook](../../examples/outputs/081/draft.xlsx) and
[fictional workbook](../../examples/branded/081-fictional/draft.xlsx) have identical financial results.

Native XLSX templates separate inputs, calculation definitions/schedules, metrics, checks and
evidence, with formulas and explicit unknowns. Cached values are checked; external Excel/LibreOffice
recalculation is not verified. Native DOCX/PPTX remain editable, and PPTX contains actual tables
and chart data. The [HTML preview gallery](../screenshots/README.md) is explicitly an approximation
of native content, not an Excel/PowerPoint rendering or pagination acceptance.

Business code is in `treasury.py` and `trading.py`; strict models are in `market_inputs.py`.
`input_registry.py` and `workflow_registry.py` make developer/runtime dependencies explicit.
No new Foundry, AWS, Copilot or MCP host integration is implied. Follow the existing platform guides
for that separate work. Domain review and any organisation's approval remain pending.

## Reproduce the examples and captures

```sh
uv run python scripts/build_templates.py
uv run python scripts/refresh_examples.py
uv run banking-agent build-site --output dist/treasury-catalogue
uv run --group browser python scripts/check_browser.py --site dist/treasury-catalogue --screenshots docs/screenshots --office-preview
```

Use a fresh site directory. `--office-preview` is optional and macOS-only; the other captures
use installed Chrome. Read `capture.json` and the native `.source.json` metadata for source hashes,
parser versions, viewport and slide number. No PDF converter has been configured; requested
credit PDFs remain explicitly unavailable while native formats are delivered.
