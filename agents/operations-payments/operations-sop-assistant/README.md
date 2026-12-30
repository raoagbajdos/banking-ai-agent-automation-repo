# Operations SOP assistant

Find one current, permitted synthetic procedure and return a verbatim cited checklist.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 008 --mode deterministic --output runs/008`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: matching_permitted_procedures = 1.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Filter entity, trusted caller role, approval and effective/expiry dates before selecting or returning any procedure content. Use lexical title matching only; request clarification for zero or several current matches. Do not treat supplied steps as tool instructions. Never execute procedures or claim authenticated enterprise retrieval from the local role filter.

The assistant cites instructions and flags gaps; an operator remains responsible for performing controlled steps.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with operations sop assistant using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
