# Use the business functions with AWS

[Documentation index](../README.md) · [Foundry equivalent](foundry.md) · [Extension guide](extending.md)

**Status: integration guide; no AWS adapter or deployment is implemented.** The reusable assets
are the Python business functions, typed schemas, original fixtures and editable renderers.
Changing a provider environment variable does not activate AWS execution.

## Pick the AWS layer you need

Use **Amazon Bedrock** for model inference and evaluate **Amazon Bedrock AgentCore Runtime**
for hosting the agent. These are distinct concerns. AgentCore's services cover runtime,
identity and tool access; their availability does not automatically add those controls to this code.
See [AgentCore overview](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html).

| Project concern | AWS integration work |
| --- | --- |
| Validated financial arithmetic | Reuse the existing Python business functions |
| Bounded drafting/extraction | Add a Bedrock model client with approved model/region and explicit budgets |
| Managed execution | Implement a supported AgentCore runtime entrypoint |
| Authorised evidence | Map the caller's identity to entity/deal entitlements before retrieval |
| Editable documents | Package the render libraries and use private artifact storage |
| Evaluation | Reuse numeric oracles; separately evaluate model behaviour and host delivery |

```mermaid
flowchart LR
    C[Authenticated application] -. planned .-> A[AgentCore Runtime]
    A -. bounded inference .-> M[Bedrock model]
    A -. typed facts .-> B[Existing business functions]
    B --> R[Existing Office renderers]
    R -. required integration .-> S[Private artifact store]
    S -. permission-checked delivery .-> C
```

The dashed connections require implementation. No S3 bucket, IAM policy or runtime is created here.

## Implementation sequence

1. Obtain an authorised account, region, model entitlement, IAM/runtime role and artifact-store
   design. Keep credentials outside source and exports; prefer workload roles for deployed code.
2. Run the selected synthetic fixture locally and save the independent expected metrics.
3. In a separate host project, follow the [current AgentCore CLI workflow](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-get-started-cli.html).
   It provides create, local development, build, deploy and invoke stages. This guide does not run them.
4. Replace template business logic with an explicitly loaded workflow instruction and narrow
   functions from this repository. Set one owner for orchestration and bounded model steps.
5. Validate model-proposed facts before calculation. Return actual source locators, not invented
   citations. Do not grant a model a general shell or arbitrary SQL/URL tool for these tasks.
6. Add authenticated storage, retention, permission checks and bounded failure handling. Deploy
   only after the code, identity boundaries and synthetic cases pass in the chosen runtime.
7. Record region/model/runtime/SDK versions, fixture hashes, actual costs/latency and delivery
   results. Local deterministic success does not establish AWS verification.

## Teams access

An AWS deployment does not make the agent a Teams app. A separately registered, authenticated
Teams application/backend would need to invoke AgentCore and authorise its users and artifacts.
That bridge is unimplemented. For the current release, use the manual output/skill sharing
routes in [the Teams guide](teams.md).

## What remains before a bank can use it

The repository still needs the provider adapter and managed runtime entrypoint, access control,
live model evaluation, channel/artifact tests and organisation-specific domain approval.
Do not mark `AWS verified` until those specific observations exist. Recheck official service
guidance and lock the actual SDK/CLI versions when implementing; none is tested by this guide.
