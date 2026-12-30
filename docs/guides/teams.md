# Share through Microsoft Teams

[Documentation index](../README.md) · [Copilot personal skills](../copilot.md) · [Foundry](foundry.md)

Choose what you want to share. A Word draft, a personal skill ZIP and a hosted conversational
agent are three different deliverables. No upload, message or publication has been performed
from this checkout.

```mermaid
flowchart TD
    Q[What should colleagues receive?] --> D[Editable draft and evidence]
    Q --> S[Personal skill package]
    Q --> H[Hosted chat agent]
    D --> F[Share files in an authorised Teams location]
    S --> I[Recipient checks eligibility and installs skill]
    H --> C[Implement Foundry or Copilot Studio deployment]
    C --> P[Test and publish using supported Teams route]
```

## A. Share a generated document

This is the simplest route available today.

1. Run the selected synthetic demo and inspect the actual output and evidence.
2. Open the Teams chat/channel approved for that review. Confirm its membership and access
   rules before sharing anything beyond the original public synthetic examples.
3. Use Teams' file-sharing interface to add the editable document and its `evidence.json`,
   `result.json` and `run.json`, or an authorised folder link containing them.
4. Say that the material is a synthetic deterministic draft, name the reviewer and note any
   unavailable formats or unresolved checks. Do not imply that the upload approves a transaction.
5. Ask the recipient to open the real editable file and source register, not just an image preview.

Suggested accompanying text (copy/edit manually; this repository sends no messages):

> Synthetic credit-review draft for human review. Please inspect the attached DOCX, evidence
> and checks. The example requests PDF, but only the editable DOCX and JSON records are available.
> No lending decision or client communication has been made.

## B. Share a personal skill ZIP

```sh
uv run banking-agent export-skill 032 --output dist/credit-personal-skill.zip
```

Review the ZIP and share it as a file through your approved location. Each recipient must
check eligibility and install it through the [personal-skill flow](../copilot.md). Receiving a
ZIP does not install an agent for everyone in the channel. Tenant policies and runtime
dependencies still apply; do not change information barriers to enable installation.

## C. Share a hosted conversational agent

**Requires new integration work.** No Teams app manifest, bot or hosted endpoint exists here.

| Route | Steps after the agent has been implemented and evaluated |
| --- | --- |
| Foundry | Select the tested active version; use Foundry's Microsoft Copilot/Teams publishing route; choose the intended audience; test an authorised recipient |
| Copilot Studio | Publish the real Studio agent; connect Teams/Microsoft Copilot channels; install for yourself; share the supported link or submit for organisational approval |
| AWS backend | Build a separate authenticated Teams application and backend bridge; invoke AgentCore with an approved identity and enforce artifact permissions |

Microsoft documents [Foundry direct publishing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot)
and [Copilot Studio Teams distribution](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams).
Audience visibility, permission to invoke the agent and downstream data permissions need separate
checks. A Studio solution must be built/exported using supported tooling; this repo's personal
skill ZIP is not such a solution.

## Recipient acceptance

Test with a recipient identity distinct from the maker: installation/discovery, explicit invocation,
one original fixture, the actual editable output, source references, denied access and failures.
Record which Teams surface and tenant configuration were used. Keep host status unverified
until that exact route has been exercised. No tenant screenshot is fabricated in these docs;
the screenshot gallery shows only the locally tested catalogue.
