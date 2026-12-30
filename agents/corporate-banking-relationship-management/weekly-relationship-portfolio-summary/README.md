# Weekly relationship portfolio summary

Aggregate a supplied synthetic relationship portfolio and surface renewals and open actions for the portfolio lead.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 027 --mode deterministic --output runs/027`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: total_exposure = 60000000.00; service_incidents = 3.00; renewals_due = 1.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. Unique client IDs and entities; one currency only without an approved FX source. Nonnegative exposure; preserve original action owners. Renewal count includes overdue dates and dates within the supplied horizon. Check action entity against client before returning it. This trusted local synthetic fixture is not an enterprise entitlement system.

The portfolio lead reviews interpretations and authorises client actions or limit changes.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with weekly relationship portfolio summary using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
