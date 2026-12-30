# Covenant monitoring and certificate checks

Apply supplied structured fictional covenant definitions, cash caps and permitted adjustments and compare a borrower certificate.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 033 --mode deterministic --output runs/033`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: permitted_cash = 5000000.00; covenant_ebitda = 20000000.00; covenant_net_leverage = 2.45; covenant_headroom = 0.55.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Require actual supplied definition/test dates, cash cap, permitted adjustments and maximum. Support only the explicit formula in the input contract. Covenant EBITDA equals reported EBITDA plus named permitted adjustments; do not substitute reported EBITDA. Permitted cash is the smaller of unrestricted cash and supplied cap. Use unrounded ratio for limit and certificate comparisons. Nonpositive covenant EBITDA is unavailable; unsupported adjustments stop for clarification. No real agreement extraction or overall compliance conclusion.

A credit specialist confirms calculations, breach status, waivers and all borrower communications.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with covenant monitoring and certificate checks using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
