# Platform documentation sources

Checked **30 December 2026** for the documentation refresh. These sources establish documented
platform routes, not an installed integration. No cloud SDK/CLI version is claimed tested here.

| Source | Used for | Repository verification |
| --- | --- | --- |
| [Microsoft personal skills](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills) | ZIP layout, upload flow, eligibility and runtime constraints | Exported ZIPs tested locally; tenant unverified |
| [Skill runtime inventory](https://learn.microsoft.com/en-us/plugins/declarative-agent-skills#available-packages-and-tools) | Preinstalled Office libraries | Tested local versions recorded in evals; host versions unverified |
| [WIQD plugin workflow](https://microsoft.github.io/wiqd/getting-started/build-a-plugin/) | Organisational plugin path | No plugin package or WIQD deployment tested |
| [Foundry agents overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) | Prompt vs hosted vs direct-model route | Documentation only |
| [Foundry Teams publishing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot) | Share a tested deployed agent through Microsoft channels | No tenant/project supplied |
| [Foundry network publishing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot-virtual-network) | Channel/network implications and permissions | Documentation only |
| [Copilot Studio Teams channels](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams) | Publication and recipient installation | No Studio solution or app tested |
| [Bedrock AgentCore overview](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) | AWS runtime and service boundaries | Documentation only |
| [AgentCore CLI workflow](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-get-started-cli.html) | Current create/dev/build/deploy/invoke path | No AWS CLI or deployment tested |
| [npm exec / npx](https://docs.npmjs.com/cli/v11/commands/npm-exec/) | Local package execution | Actual local tarball smoke check in STATUS |
| [Ruff configuration](https://docs.astral.sh/ruff/configuration/) | Project formatter/linter configuration | Resolved tool version in uv.lock and STATUS |

The Foundry skill's dependency check stopped because `azd` is missing. No dependency installation,
cloud command, account access, provision, publication or outbound Teams message followed that check.
Recheck these official pages and record actual SDK/tool versions when implementing a host adapter.

## Native templates and branding checked 2026-12-30

The implementation retains locked python-docx 1.2.0, python-pptx 1.0.2 and XlsxWriter 3.3.7.
Chart data and shape editing follow [python-pptx chart documentation](https://python-pptx.readthedocs.io/en/latest/user/charts.html).
Workbook formulas use explicit checked fixture caches as described by
[XlsxWriter formula documentation](https://xlsxwriter.readthedocs.io/working_with_formulas.html);
external Excel/LibreOffice recalculation was not exercised.
DOCX styling follows [python-docx style documentation](https://python-docx.readthedocs.io/en/latest/user/styles-using.html).
The JSON branding and catalogue migration formats are repository contracts, not host standards.
No platform route changed or received new tenant/cloud verification in this batch.
