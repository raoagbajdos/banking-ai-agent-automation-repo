# Annual relationship review

Compare two full-year relationship periods and prepare a review of bank revenue, approved exposure and service incidents.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 022 --mode deterministic --output runs/022`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: revenue_change = 500000.00; revenue_growth_percent = 25.00; exposure_change = 4000000.00; incident_change = -2.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Require consecutive full financial years and identical entity, currency and units. Relationship revenue is bank income from the relationship, not borrower turnover. Growth is (current minus prior)/prior times 100; zero prior revenue is unavailable. Negative revenue or exposure needs clarification. Preserve negative change values. Objectives are review questions, never inferred achievements.

The relationship owner approves the commercial plan; credit decisions remain in the credit process.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with annual relationship review using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
