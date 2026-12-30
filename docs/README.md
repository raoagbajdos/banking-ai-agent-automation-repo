# Documentation

Start with a task below. Runnable examples use original synthetic data. Cloud and tenant
guides describe the integration work required; their existence does not establish deployment.

## Use

- [Run a workflow and understand its files](quickstart.md).
- [Choose an implemented workflow](../agents/README.md).
- [See real screenshots and reproduce them](screenshots/README.md).
- [Build or inspect personal skills for Microsoft 365 Copilot](copilot.md).
- [Share through Microsoft Teams](guides/teams.md).
- [Run the local Node / npx launcher](../packages/cli/README.md).

- [Treasury and trading: inputs, exact commands and independent expected values](guides/treasury-trading.md).
- [Editable template gallery](../templates/README.md) and [organisation branding](../branding/README.md).

## Extend

- [Change inputs, add business logic, create a workflow or introduce a model](guides/extending.md).
- [Set up the Python repository and run checks](guides/development.md).
- [Architecture, execution sequence and host boundaries](architecture.md).
- [Microsoft Foundry integration path](guides/foundry.md).
- [Amazon Bedrock / AgentCore integration path](guides/aws.md).
- [Capabilities and verification matrix](../adapters/README.md).
- [Source links and checked dates](sources.md).

- [Additive catalogue migration and preserved identities](../catalogue/README.md).

## Maintain

- [Contribution process](../CONTRIBUTING.md), [security](../SECURITY.md) and [conduct](../CODE_OF_CONDUCT.md).
- [Acceptance contract](../ACCEPTANCE_CRITERIA.md) and [evaluation evidence](../evals/README.md).
- [Actual status](../STATUS.md), [roadmap](../PLAN.md) and [engineering report](../REPORT.md).
- [0.3.0 engineering preview](release-notes-0.3.0.md).
- [Changelog](../CHANGELOG.md) and [original design archive](design/README.md).

| Route | Available in this checkout | Verification |
| --- | --- | --- |
| Python CLI | Eighteen demos, inventory, capability report, catalogue/export | Local tests; see STATUS |
| Copilot personal skill | Standalone ZIP builder and historical examples | Isolated local execution; tenant unverified |
| Local npx | Private tarball launcher delegating to Python | Local smoke checks; no registry publication |
| Teams documents / skills | Manual sharing instructions | No Teams upload performed |
| Foundry / Bedrock AgentCore | Integration design and handoff checklist | No provider/runtime adapter or deployment |
| Hosted Teams agent | Foundry / Copilot Studio paths documented | No hosted endpoint or Teams app built |

Eighty-six catalogue entries still lack their own runnable implementation. Full Office
layout/recalculation and domain review remain pending. Follow PLAN.md for implementation milestones.
