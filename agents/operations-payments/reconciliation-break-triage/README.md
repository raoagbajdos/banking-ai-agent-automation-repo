# Reconciliation break triage

Propose unambiguous bank/ledger matches and give an operations reviewer an evidence-linked break register.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 001 --mode deterministic --output runs/001`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: proposed_matches = 1.00; signed_balance_difference = -5.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Match only identical references and accounts, signed amounts within the supplied tolerance, and dates within the supplied window. A candidate must be unique on both sides. Preserve ambiguous and unmatched items; never post an adjustment. Credits are positive, debits negative in both datasets. Difference is bank minus ledger. Tolerance is explicit, capped at GBP 1.00 for this demo.

An operations reviewer approves adjustments; no posting or movement of funds.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with reconciliation break triage using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
