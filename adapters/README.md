# Adapter evidence

No provider or cloud-host adapter is implemented in this checkpoint.
The deterministic local runner and standalone personal-skill exporter are exercised separately.
Selecting live mode fails clearly instead of falling back to mock success.

Start with the [Copilot guide](../docs/copilot.md), [Foundry guide](../docs/guides/foundry.md),
[AWS guide](../docs/guides/aws.md) or [Teams guide](../docs/guides/teams.md).
The [local Node/npx launcher](../packages/cli/README.md) delegates to the Python checkout;
it is available developer tooling rather than a provider or cloud-host adapter.

| Target | Implementation | Live model evaluation | Host validation | Missing evidence |
| --- | --- | --- | --- | --- |
| Microsoft 365 personal skill | ZIP exporter and portable scripts | None | Unverified | Eligible tenant, installation/discovery/invocation and real output review |
| Microsoft 365 plugin | Not implemented | None | Unverified | WIQD route, app/agent/tool contracts and tenant |
| Copilot Studio | Not implemented | None | Unverified | Real solution source/export, environment and connections |
| Microsoft Foundry | Not implemented | None | Unverified | Account, model deployment/endpoint, identity, artifact and publishing tests |
| AWS / Bedrock AgentCore | Not implemented | None | Unverified | Account, region, model entitlement, IAM and runtime deployment |
| Codex / GitHub Copilot | Canonical SKILL.md sources only | None | Unverified | Exact host profile/configuration and invocation observations |
| Hosted API / MCP | Not implemented | None | Unverified | Tested current SDK/runtime, transport, authentication and entitlement service |

Future adapters must map explicit capabilities over shared business functions, use bounded
configuration and unsupported-feature errors, and keep provider SDK objects out of arithmetic.
No adapter implementation may infer cross-host equivalence or production approval.
