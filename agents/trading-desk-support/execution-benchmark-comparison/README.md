# Execution benchmark comparison

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 103 --mode deterministic --output runs/103-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.xlsx`, `draft.docx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/103 in the source checkout.

## Definitions and limits

Simple cash equities, positive execution/benchmark prices and multiplier one. Execution VWAP = sum(quantity*price)/sum(quantity); side sign +1 buy, -1 sell. Adverse bps = sign*(VWAP/benchmark-1)*10000. Monetary adverse difference = sign*(VWAP-benchmark)*executed quantity. Positive means worse. Fees are positive costs reported separately; all-in is adverse amount plus fees. Show fill rate only against a supplied positive order quantity. Aggregate within one currency using benchmark-notional weights. Benchmark timestamp must precede fills within supplied freshness. This is not market impact, full implementation shortfall or best-execution certification; unfilled opportunity cost excluded.

## Independent expected metrics

B1_execution_vwap = 101.000000; B1_adverse_bps = 100.00; B1_adverse_amount = 100.00; B1_fill_rate = 50.00; S1_execution_vwap = 99.000000; S1_adverse_bps = 100.00; S1_adverse_amount = 100.00; S1_fill_rate = 100.00; total_adverse_amount = 200.00; total_fees = 5.00; all_in_adverse_cost = 205.00; benchmark_notional_weighted_bps = 100.00.

Difficult fixture: reject non-positive fill quantity. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/trading.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
