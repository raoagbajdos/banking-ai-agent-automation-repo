# Daily liquidity position briefing

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 081 --mode deterministic --output runs/081-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.xlsx`, `draft.docx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/081 in the source checkout.

## Definitions and limits

Account-only as-of model: confirmed total less restricted cash equals opening available cash. Include only later flows through cutoff that are not explicitly included in the balance. Restricted cash and undrawn facilities are separate and never added to projected available cash. Missing/stale balances are unavailable, not zero. Each account retains its entity and currency; cross-account/FX aggregation is unsupported. Compare only supplied buffers.

## Independent expected metrics

A1_opening_available = 100.00; A1_restricted_cash = 30.00; A1_inflows = 30.00; A1_outflows = 50.00; A1_projected_cash = 80.00; A1_buffer_headroom = -10.00.

Difficult fixture: partial; missing balance, not zero. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/treasury.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
