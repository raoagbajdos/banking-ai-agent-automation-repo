# Evidence-linked desk briefing

Create an editable draft from supplied synthetic evidence; the accountable reviewer owns all decisions.

## Run

```sh
uv run banking-agent demo 104 --mode deterministic --output runs/104-01
```

Requires Python 3.10+, uv and locked dependencies. No cloud key. Input preparation: copy the full examples folder, retain IDs/source references, use timezone-aware timestamps, entity/currency/units and the input schema. For a copied fixture add `--input /path/to/input.json`.

Expected files: `draft.docx`, `draft.pptx`, `result.json`, `evidence.json`, `run.json`. Native editable templates and their field dictionary live in assets; completed examples are under examples/outputs/104 in the source checkout.

## Definitions and limits

Use supplied synthetic files only. Separate timestamped observed facts, comments attributed to sources and unavailable sections. Same-topic/same-instant differing values are conflicts; normal market changes at different times are not automatically contradictions. Flag stale sources against supplied maximum age. Preserve event offsets and IANA time zones; reject contradictory offsets. Approved P&L/risk snapshots reuse the committee snapshot contract. No feed, news subscription, risk-limit test (088), trade recommendation or external message.

## Independent expected metrics

snapshot_P1 = 125.00; snapshot_R1 = 10.00; observation_count = 1.00; stale_observation_count = 0.00; conflicting_topic_count = 0.00.

Difficult fixture: partial; conflicting observations. Domain review pending; no live model or host integration verified.

## Extend and customise

Business function: `src/banking_agents/trading.py`. Typed inputs: market_inputs.py. Renderer definitions, not edits to the downloaded native template, control future generated outputs. Use `--brand branding/fictional.json` to test a different profile without changing financial facts.

[Usage](../../../docs/quickstart.md) · [Treasury/trading guide](../../../docs/guides/treasury-trading.md) · [Templates](../../../templates/README.md) · [Branding](../../../branding/README.md) · [Copilot](../../../docs/copilot.md) · [Extension](../../../docs/guides/extending.md)
