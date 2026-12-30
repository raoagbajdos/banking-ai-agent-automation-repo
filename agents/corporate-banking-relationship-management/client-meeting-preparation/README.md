# Client meeting preparation

Turn supplied profile, objectives and permitted actions into an editable meeting brief and discussion deck.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 021 --mode deterministic --output runs/021`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: open_actions = 2.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Preserve the profile and objectives as supplied facts, count only open actions and label overdue against preparation date. Reject actions from another entity and duplicate action IDs. Do not invent research, financials, product advice, decisions or client communications. The meeting must not predate preparation.

The relationship manager validates facts, proposed talking points and any client advice.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with client meeting preparation using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
