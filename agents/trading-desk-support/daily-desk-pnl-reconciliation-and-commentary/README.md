# Daily desk P&L reconciliation and commentary

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 101 --mode deterministic --output runs/101-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.xlsx`, `draft.docx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/101 in the source checkout.

## Definitions and limits

Positive amounts mean profit, negative amounts mean loss/cost. Sum supplied approved components, including signed fees. Unexplained residual equals reported P&L minus component sum. Compare absolute residual with supplied tolerance, inclusive at the boundary. Notes are attributed to supplied sources. No independent book valuation, Greek attribution, market explanation or trade action.

## Independent expected metrics

reported_pnl = 125.00; component_sum = 120.00; fees = -10.00; unexplained_residual = 5.00.

Difficult fixture: reject duplicate component ID. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/trading.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
