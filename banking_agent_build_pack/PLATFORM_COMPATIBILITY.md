# Platform compatibility and distribution decisions

Checked against official documentation on **30 December 2026**. These are documented capabilities and design decisions, not a claim that this build pack has been deployed or tested in a Microsoft/AWS tenant.

## Recommended paths

| Target | What to ship | Main constraints | Verification required |
| --- | --- | --- | --- |
| No-account preview | Original sample inputs and generated outputs on a static catalogue | Demonstrates artifact quality; does not run a live model | Verify files, calculations and displayed provenance |
| Local developer demo | Python runner, locked dependencies and synthetic fixtures | Local dependencies still required; deterministic mode must be labelled | Clean-machine run and meaningful expected-output checks |
| Microsoft 365 Copilot personal skill | ZIP with `SKILL.md` at archive root and bundled resources | Premium account; unsupported in Information Barriers tenants; host runtime restrictions | Install, select, invoke, process example and inspect output in the exact target experience |
| Microsoft 365 plugin | Supported app package, optional agent, skills and remote connectors | Tenant policy, connections and host limits; packages do not host remote Python services | Validate the built package, then test installation and runtime separately |
| Copilot Studio | Source plus a real exported/built Power Platform solution | Connection references, knowledge, environment and channel setup may need additional work | Fresh-environment import and end-to-end workflow |
| Direct Foundry publishing | Foundry agent and supported Microsoft 365/Teams publishing assets | Current published-agent file, citation and network limitations | Test each channel; prove document ingestion and artifact return |
| Hosted Python API/MCP | Container/service plus authenticated OpenAPI and/or Streamable HTTP MCP endpoint | Identity, authorisation, hosting and data access are deployment responsibilities | Client-specific tool discovery, auth and business-result checks |
| AWS deployment | Shared Python functions with Bedrock inference and/or AgentCore runtime adapter | Cloud account, entitlements, region, IAM, storage and deployment configuration | Live adapter and runtime checks; no inferred parity from Azure tests |
| Codex and developer assistants | Agent Skills and supported host-specific configuration | Execution tools, network and instruction loading differ by host | Host-specific installation, invocation and tool checks |
| GitHub Copilot | Supported `.agent.md` profile and separate MCP setup when needed | GitHub cloud, CLI and IDE properties differ; distinct from Microsoft 365 | Test the specific GitHub/IDE target |
| npm / `npx` | Optional versioned scaffolding/demo/export CLI | Executes an npm package; does not grant cloud/tenant permissions | Verify package ownership and a clean installation before publishing commands |

## Decisions that should remain explicit

### Personal skills are a useful entry point, with a major banking constraint

Microsoft documents direct `SKILL.md`/ZIP uploads for Premium Copilot users, but excludes tenants using Purview Information Barriers. Skills use a restricted runtime: scripts cannot install packages or make authenticated network calls. Use an enabled connector for external systems. This means some target banks will need another approved route; never advise disabling information barriers to install a skill. [Microsoft skill authoring and runtime guide](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills).

For the actual user experience, see [Microsoft's skill creation and editing guide](https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot). Tenant availability must be checked rather than assumed.

### Packaging does not create a universal agent

Work IQ Dev Tools can compose Microsoft 365 plugins from agents, skills and connectors. Existing import/export features have documented interoperability gaps. Reuse the tool where it fits and report unsupported capabilities. [WIQD plugin guide](https://microsoft.github.io/wiqd/getting-started/build-a-plugin/).

Microsoft distinguishes test sharing, organisation publication and Marketplace publication. Public availability still depends on customer administration and user setup. [Microsoft distribution guide](https://learn.microsoft.com/en-us/plugins/publish).

Copilot Studio solution exports can omit separately stored dependencies and require connection/environment configuration. A ZIP of this repository is not an importable Power Platform solution. [Copilot Studio export/import](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export).

### Keep document delivery separate from the choice of model host

Foundry offers direct Microsoft 365/Teams publishing without an inherently separate Azure Bot Service resource. [Foundry publishing overview](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot).

Its current direct-publishing route documents unavailable Microsoft 365 file uploads and native citations, and a public, authenticated, source-filtered Activity Protocol path rather than Private Link for channel traffic. Teams support differs. Choose an ingestion/output route deliberately and retain an evidence register in the generated document. These are limits of that publishing route, not a statement about every Copilot integration. [Foundry REST publishing and limitations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot-virtual-network).

### Use the current AWS path

AWS states that Bedrock Agents Classic stopped accepting new customers on 30 July 2026; Bedrock models, Knowledge Bases and Guardrails are unaffected. New managed-agent work should evaluate AgentCore. [AWS migration notice](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html).

An adapter is an explicit mapping of models, tools, identity, storage, retrieval and telemetry. It is not a provider-name string that guarantees equivalent behavior.

### Files have different responsibilities

`AGENTS.md` is repository guidance for coding agents. `SKILL.md` is the portable skill entrypoint with required metadata. This project chooses `instruction.md` for runtime business instructions and `agent.yaml` for its own manifest. They must be loaded explicitly. [OpenAI customisation](https://learn.chatgpt.com/docs/customization/overview), [Agent Skills specification](https://agentskills.io/specification).

GitHub Copilot profiles have platform-specific properties; for example their `mcp-servers` field is not used by IDE custom agents. [GitHub configuration reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration).

## Evidence record for compatibility claims

For each tested workflow/target, record:

- Workflow ID/version and source revision.
- Exporter/toolchain version and build date.
- Target product and host, account/tenant prerequisites and permission scope.
- Model/provider and runtime configuration, without secrets.
- Installation/import check, discovery check and explicit invocation check.
- Actual fixtures, results, generated artifacts and material limitations.
- Test date, reviewer and evidence location.

Use separate statuses: `not-implemented`, `source-validated`, `package-validated`, `installation-verified`, and `workflow-verified`. A more advanced status needs corresponding evidence. Do not inherit one workflow's success automatically across all 100 workflows.

## Additional official sources

- [Copilot Studio existing MCP server integration](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent)
- [AWS AgentCore overview](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [npm exec / npx](https://docs.npmjs.com/cli/v11/commands/npm-exec/)
- [OpenAI skill authoring](https://learn.chatgpt.com/docs/build-skills)

Review the exact supported schema/version and host limits when implementing. Documentation verification establishes what is documented, not what has been tested by this project.
