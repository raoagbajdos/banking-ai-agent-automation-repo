# KYC document completeness review

Check supplied document types, required fields and dates against a current fictional onboarding checklist and draft missing-item follow-up.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 091 --mode deterministic --output runs/091`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: incomplete_document_types = 2.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Require a current entity-matched supplied policy, exact required-field mapping and uniquely identified documents. Reject duplicate versions of one type for reviewer selection. Identify missing, expired and incomplete types without authenticating documents. Expiry date is inclusive. Completeness is not risk classification, AML clearance, regulatory compliance or onboarding approval. No proprietary/regulatory rulebook included.

An authorised reviewer verifies authenticity and determines onboarding and risk classification; completeness is not clearance.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with kyc document completeness review using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
