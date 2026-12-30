# Financial statement spreading

Map structured reported source lines into a financial spread and check the balance-sheet identity with source-to-cell evidence.

## Try the synthetic example

From the checkout root: `uv run banking-agent demo 031 --mode deterministic --output runs/031`. Open the generated editable draft and evidence.json. The source fixture is `examples/input.json`; actual checked outputs will be linked from the catalogue after a verified run.

Expected values: assets = 100000000.00; liabilities = 65000000.00; equity = 35000000.00; revenue = 120000000.00; expenses = 105000000.00; balance_difference = 0.00; reported_profit = 15000000.00.

## Requirements, limits and installation

Local Python 3.10+ and locked dependencies; no cloud key. Deterministic only, not a live-model agent. This fixture supplies structured lines, not OCR. Require entity, currency, period and unit agreement and explicit approved account mapping. Sum mapped amounts; assets minus liabilities minus equity must fall within supplied tolerance. Positive reported balances only in this fictional convention; unsupported negative balances require clarification. Reported profit is revenue minus supplied expenses, without adjustments or annualisation.

An analyst verifies source mapping and adjustments before any credit decision or downstream model use.

Domain review pending; no host installation verified. Personal skill exports are a separate, unverified host route.

## Starter request

“Help me with financial statement spreading using these supplied synthetic records. Return an editable draft, evidence and unresolved issues for my review.”

## Engineering

Runtime rules: instruction.md. Input/output contracts are local JSON schemas. Shared bounded implementation: src/banking_agents/workflows.py in the checkout.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
