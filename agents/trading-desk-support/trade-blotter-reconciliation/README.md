# Trade-blotter reconciliation

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 102 --mode deterministic --output runs/102-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.xlsx`, `draft.docx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/102 in the source checkout.

## Definitions and limits

Normalise both exports to the explicit identity field mapping. Stable trade IDs select highest integer revision; a cancelled highest revision removes the active trade. Gaps are allowed in snapshot revisions; duplicate revisions remain unresolved and no winner is selected. Selected revisions and all fields must agree within explicit quantity/price tolerances; dates and text match exactly. Missing quantity/price is not zero or a match. No fuzzy matching, booking or settlement.

## Independent expected metrics

exact_matches = 1.00; field_mismatches = 1.00; unmatched_records = 2.00; cancelled_both = 0.00; unresolved_duplicates = 0.00.

Difficult fixture: partial; unresolved duplicate. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/trading.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
