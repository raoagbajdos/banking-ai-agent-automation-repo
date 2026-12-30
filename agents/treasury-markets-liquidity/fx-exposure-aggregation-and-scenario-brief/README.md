# FX exposure aggregation and scenario brief

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 085 --mode deterministic --output runs/085-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.xlsx`, `draft.pptx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/085 in the source checkout.

## Definitions and limits

Linear cash-flow translation only. Rate is reporting-currency units per unit of exposure currency. Show gross positive and gross negative signed exposure before netting, and net only within explicitly permitted entity/currency/bucket groups. Apply only supplied fractional rate shocks. Preserve unrounded arithmetic and display money to two places. Derivative notionals, stale rates, unsupported scopes/instruments and non-positive shocked rates are rejected. Scenario translation is not a forecast or hedge recommendation.

## Independent expected metrics

group_1_gross_positive = 1000.00; group_1_gross_negative = 0.00; group_1_net = 1000.00; group_1_base_translation = 850.00; group_1_scenario_1_translation = 935.00; group_1_scenario_1_change = 85.00.

Difficult fixture: reject unsupported instrument. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/treasury.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
