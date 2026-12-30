# Letter of credit discrepancy review

Compare structured presentation facts with checker-supplied fictional LC terms and draft a potential-discrepancy register.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 012 --mode deterministic --output runs/012`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: potential_discrepancies = 4.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Use only supplied terms, never embed ICC rules. Check amount, beneficiary, latest shipment date, expiry, explicit presentation interval and required document types. Dates are inclusive; presentation must not precede shipment. Nonempty amendments require consolidated checker-approved terms rather than silently choosing a version. Output is not a refusal, issuance, waiver, legal conclusion or payment decision.

A qualified checker confirms discrepancies and any refusal, waiver or payment decision.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with letter of credit discrepancy review using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
