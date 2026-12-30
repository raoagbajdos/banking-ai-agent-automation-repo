# Use the business functions with Microsoft Foundry

[Documentation index](../README.md) · [Teams publishing](teams.md) · [AWS equivalent](aws.md)

**Status: integration guide, not a deployed adapter.** The repository supplies local Python
business functions, schemas, runtime instructions and evaluation fixtures. It does not yet
supply a Foundry resource, hosted agent, authenticated tool endpoint or model invocation.
`uv run banking-agent doctor` reports that boundary explicitly.

## Choose the route

Foundry supports configured prompt agents, hosted code agents and direct model API access.
For this project's Office rendering, a hosted Python route gives the engineer control over
libraries and artifact storage. A prompt agent would need separate approved tools for the same
business functions. See the [current Foundry overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview).

```mermaid
flowchart LR
    U[Authorised user] -. planned .-> H[Foundry agent and identity]
    H -. typed facts .-> B[Existing banking business functions]
    B --> R[Existing renderers and evidence]
    R -. required integration .-> S[Private artifact store]
    H -. bounded narrative .-> M[Approved model deployment]
    S -. authenticated download .-> U
```

Solid links represent existing local computation/rendering. Dashed links require a new,
tested integration. A personal skill ZIP is not a Foundry deployment package.

## Prerequisites

Have an authorised Azure subscription/project, approved region/model access, deployment and
identity permissions, an artifact-storage design and an accountable reviewer. Select a supported
Python/SDK runtime from the official guide and lock/test it in the host project. The local core
uses Python 3.10+, but that does not establish compatibility with every cloud SDK.
The Foundry skill dependency check in this workspace found `azd` missing; no Azure command ran.

## Implementation sequence

1. **Prove the local baseline.** Run `uv run banking-agent demo 032 --mode deterministic`
   and reproduce the fixture metrics before adding a model.
2. **Choose one orchestration owner.** Put the bounded workflow in a separate hosted-agent
   project, or use Foundry's prompt-agent orchestration with narrow backend tools. Avoid stacked planners.
3. **Reuse contracts and business logic.** Load the chosen package's `instruction.md`, validate
   input against its schema and call its business function. Keep the model out of arithmetic.
4. **Add identity and data access.** Authorise tenant, user, entity and deal before retrieval;
   isolate source files, caches, logs and generated artifacts. Use managed identity where supported.
5. **Add bounded model work.** Draft only from authorised facts and calculations. Record the
   real model deployment, limits, errors and evidence. A missing model setup must fail clearly.
6. **Deliver artifacts.** Store Office files and evidence privately, with authenticated download
   checks and retention. Do not turn a local file path into a public link.
7. **Evaluate in that project.** Repeat independent fixture assertions, unavailable denominators,
   conflicting sources, source entitlements, timeouts and artifact failures. Add a human-calibrated
   narrative rubric and record actual provider/model, cost and latency when measured.

For a local callable starting point, inspect [runner.py](../../src/banking_agents/runner.py),
[credit.py](../../src/banking_agents/credit.py) and [workflows.py](../../src/banking_agents/workflows.py).
They are library entrypoints, not an authenticated network API. The host wrapper is required work.

## Make it available in Teams

Only after the cloud agent works, use [Microsoft's publishing flow](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot)
and [our Teams guide](teams.md). Test channel-specific ingestion, artifact return and source references.
The [REST/network guide](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot-virtual-network)
describes a public, authenticated Activity route for Microsoft 365 traffic; do not assume that
publishing supplies a private-only channel or document/citation parity.

## Record the result

Record source revision, runtime/SDK versions, project/region, non-secret deployment identifier,
fixture hashes, model behaviour, artifact delivery, identity failures and the exact channel tested.
Keep `host_validation` unverified until installation and representative execution have occurred.
No commands in this guide provision billable resources or publish on the user's behalf.
