# Treasury committee reporting

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 090 --mode deterministic --output runs/090-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.pptx`, `draft.xlsx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/090 in the source checkout.

## Definitions and limits

A complete standalone supplied-snapshot contract: each value carries entity, currency, units, period, date, definition, source_run and source_ref. Source_run is a supplied synthetic identifier, not a claim that a prior agent executed. Require compatible dates/periods/currencies and preserve each definition; do not add heterogeneous metrics. Missing sections remain unavailable. Decisions and actions require named reviewers/owners; no effects occur.

## Independent expected metrics

snapshot_L1 = 80.00; snapshot_F1 = 40.00; snapshot_R1 = 10.00; snapshot_S1 = 85.00.

Difficult fixture: reject incompatible snapshot currency. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/treasury.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
