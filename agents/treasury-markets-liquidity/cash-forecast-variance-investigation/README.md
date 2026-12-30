# Cash forecast variance investigation

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 082 --mode deterministic --output runs/082-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.xlsx`, `draft.docx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/082 in the source checkout.

## Definitions and limits

Signed variance is actual minus forecast. Mapped record IDs and supplied dates establish timing differences; equal amounts alone do not. Separate amount, timing, amount-and-timing, unmatched and incomplete-period states. Full-period variance is unavailable until complete_through equals period_end. Keep currency/entity fixed; no favourable/adverse label or business cause inferred. Owners are source fields.

## Independent expected metrics

period_forecast = 50.00; reported_actual = 40.00; period_variance = -10.00.

Difficult fixture: partial; full-period variance unavailable. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/treasury.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
