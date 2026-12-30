# Banking Agent Kit — project blueprint

**Design date:** 30 December 2026  
**Current deliverable:** researched specification and Codex build pack  
**Intended final product:** 100 usable banking workflow templates with supported installation and extension routes  
**Working name:** Banking Agent Kit; naming and package availability are unverified

## Recommendation

Build a library of complete banking workflows: inputs, reusable expertise, deterministic calculations, original templates, evidence and useful editable outputs. The value is the work completed and checked, rather than the number of agent names.

The intended opening line is:

> Open source banking workflows for Copilot and Python. Start with a sample, generate a useful draft, and connect your own systems when ready.

The first catalogue focuses on wholesale and institutional banking and supporting control functions. It covers operations, trade finance, corporate banking, credit, internal corporate finance/FP&A, investment banking/M&A, ECM, DCM, treasury and compliance. Retail banking, wealth, HR and engineering can become later collections. “100” is a curated product scope, not an externally established ranking of the industry's most valuable tasks.

This build pack specifies all 100. It does not contain 100 running agents, tested Microsoft packages or a published npm CLI. The ten P0 workflows are the recommended first implementation milestone; the final target remains all 100.

## What makes the idea worth pursuing

The useful unit is a banking work product: a credit memo, spread, annual review, LC discrepancy register, reconciliation investigation or financing deck. A good template should answer five questions before installation:

1. What will it produce?
2. What do I need to provide?
3. Can I see a realistic example?
4. Which parts can I change?
5. How do I verify its findings?

Microsoft already publishes financial-services scenarios, including credit memo generation. This is evidence of an existing use-case category, not evidence that a particular open-source product will succeed. Differentiate through reusable files, tested code, source-linked outputs and an easy installation path. [Microsoft lending scenario](https://adoption.microsoft.com/en-gb/scenario-library/financial-services/speed-credit-memo-generation/).

A broad catalogue will help discovery. Credible demonstrations, repeat use and contributor trust will determine whether people keep using it. No launch plan can guarantee GitHub stars.

## Product experience

### Banker: choose a task and get an editable result

The workflow page starts with a screenshot or rendered preview of a real synthetic output. It includes sample source documents, an example request and a download/install action for supported environments. Setup explains the particular account and tenant requirements before the user invests time.

Suggested first request:

> Prepare a draft credit memo for this fictional borrower using the supplied financial statements and facility terms. Include the ratio table, sources, unresolved questions and a review checklist. Give me an editable Word document and a PDF review copy if this runtime supports it.

The first run must make no assumptions about access to employer documents. It should work with the supplied synthetic case. A user can then replace the example with authorised files and adapt the template to the organisation's approved workflow.

### Power user: customise the work product

Offer template replacement, terminology, sector and currency settings, report sections, approved policy references and configurable business definitions. Keep defaults explicit. A user should be able to improve a credit memo without modifying the shared runtime.

### Engineer: connect approved systems

Expose the same business functions through Python, APIs and MCP. Offer Foundry and AWS adapters, optional permission-aware retrieval, deployment examples and local configuration. Treat identity, entitlements and output access as part of the connector contract.

### Three distribution levels

| Level | What the user gets | What the maintainer must prove |
| --- | --- | --- |
| Preview and local demo | Synthetic inputs, example outputs, a no-key deterministic demonstration | Numbers and artifacts are real; mock behavior is labelled |
| Copilot skill or agent package | Supported personal skill, plugin or Studio route with clear prerequisites | The actual package installs and executes in the named target |
| Connected deployment | Hosted Python tools, provider adapter, data connectors and optional retrieval | Identity, permissions, data flow and full workflow work in the specified environment |

See `PLATFORM_COMPATIBILITY.md` for the current documented constraints. Do not merge these levels into a claim that one ZIP works everywhere.

## Architecture

```mermaid
flowchart TD
    A[Copilot skill or agent] --> B[Workflow contract]
    C[Local demo or API client] --> B
    B --> D[Python calculations and checks]
    B --> E[Model adapter]
    B --> F[Authorised evidence retrieval]
    D --> G[Document renderer]
    E --> G
    F --> G
    G --> H[Editable draft and evidence register]
    H --> I[Human review]
```

Some personal-skill workflows can run within the host's document-processing sandbox. Connected workflows call hosted tools through supported connectors. The common contract should not assume those are the same runtime.

The model interprets language, extracts candidate facts and drafts explanations. Python owns financial calculations, matching rules, consistency checks and structured document assembly. A simple workflow does not need multiple agents. Add specialist agents when separate permissions, expertise or independent verification create a measurable benefit.

Keep Foundry optional for the first example. Microsoft 365 declarative experiences can already orchestrate their own tools; adding a second full planner for every task creates complexity. Decide which component owns orchestration. Use Foundry when a team needs its managed capabilities or a controlled backend workflow.

RAG means retrieving relevant authorised source material before producing the answer. Use it where the volume and reuse of documents justify a search layer. Three uploaded source files do not automatically require a vector database.

### Shared components

| Component | Reused behavior |
| --- | --- |
| Financial facts | Value, currency, unit, period, accounting basis, source and confidence/validation state |
| Calculations | Ratios, cash flows, scenario assumptions, reconciliation totals and checks |
| Evidence | Document versions, page/cell/record locators, calculation lineage and unresolved conflicts |
| Documents | Editable Word, Excel and PowerPoint templates with validated PDF conversion |
| Tools | Narrow input/output contracts rather than unrestricted code execution |
| Run state | Status, retries, timeouts, budgets, artifacts and review decisions |
| Adapters | Explicit mappings for each model, host, retrieval service and identity layer |

One shared runtime can host many configured workflows. Separate deployments by an actual data or permission boundary when required, rather than automatically creating 100 services.

## Workflow package contract

Each package should include a business guide, a manifest, input/output schemas, reusable instructions, original templates, synthetic fixtures and evaluations.

| File | Purpose |
| --- | --- |
| `AGENTS.md` | Engineering guidance for the coding agent maintaining this package |
| `SKILL.md` | Skill metadata and procedural entrypoint |
| `instruction.md` | Explicitly loaded runtime banking instructions |
| `agent.yaml` | Repository-owned manifest: identity, versions, contracts, dependencies and maturity |
| `input.schema.json` | Required and optional inputs with typed fields |
| `output.schema.json` | Structured results and artifact/evidence contract |
| `assets/` | Editable original templates and rendering resources |
| `examples/` | Normal and difficult synthetic examples plus real outputs |
| `evals/` | Expected outcomes and meaningful failure cases |

The Agent Skills standard specifies `SKILL.md`, not `skills.md`. `instruction.md` and `agent.yaml` are chosen project conventions, not universal host entrypoints. `AGENTS.md` guides development rather than automatically configuring a banking runtime. [Agent Skills specification](https://agentskills.io/specification), [OpenAI project guidance](https://learn.chatgpt.com/docs/customization/overview).

Do not duplicate the same business rule across all these files. The skill should load or reference the canonical instructions, and exporters should package the referenced files. The reference specification included in this pack illustrates the division; it is not a runnable skill.

## Ten initial reference workflows

The initial ten are IDs **001, 008, 012, 021, 022, 027, 031, 032, 033 and 091**. The catalogue lists their detailed inputs, outputs, tools and decision boundaries.

| Workflow | Why start here |
| --- | --- |
| Reconciliation break triage | Demonstrates matching, exceptions and deterministic checks |
| Operations SOP assistant | Demonstrates evidence retrieval and procedure/version handling |
| Letter of credit discrepancy review | Demonstrates document comparison and traceable exceptions |
| Client meeting preparation | Gives a relationship manager an immediately recognisable work product |
| Annual relationship review | Combines financial, commercial and service evidence |
| Weekly relationship portfolio summary | Demonstrates aggregation, prioritisation and deck generation |
| Financial statement spreading | Establishes reusable structured financial data and source mapping |
| Credit memorandum drafting | Demonstrates an end-to-end, evidence-backed credit draft |
| Covenant monitoring and certificate checks | Demonstrates configurable definitions and arithmetic |
| KYC document completeness review | Demonstrates checklist completion and missing-information handling |

Use the same fictional borrower across financial spreading, covenant calculations, credit memo and relationship-review demonstrations. This shows a joined-up workflow and reduces duplicate implementation. Use additional cases for the operations, LC and KYC tasks; don't force unrelated documents into one artificial scenario.

The user's Python/Azure background fits the shared runtime and deployment work. A relationship manager can assess the briefing, review and client-service outputs using synthetic data, while credit and trade-finance specialists review the more specialised definitions. Their review should improve the examples rather than imply approval from their employers.

## What “out of the box” should mean

Define it precisely: the package contains everything required to reproduce its stated synthetic example in the documented environment. It does not mean it has credentials for a bank's systems, a production policy set, market-data entitlements or organisational approval.

Each workflow should display a compact status record:

- Catalogue/design status.
- Local deterministic demo status.
- Live model evaluation status.
- Installation and workflow verification by host.
- Last verified version/date.
- Remaining dependencies and limitations.

This clarity makes a repository easier to trust. A user can decide whether to try the example, contribute missing functionality or deploy a verified route.

## Financial correctness and decision ownership

Use deterministic calculations with explicit definitions, units and time periods. A covenant uses the signed agreement's definition rather than a generic formula. A ratio against a negative or zero denominator may be undefined or unsuitable; the software should expose that fact. Reported and adjusted EBITDA must remain distinct. Borrower type matters: industrial-company metrics do not automatically fit a bank.

Evidence belongs in the output, not only in an internal log. A reviewer should be able to trace an EBITDA value to a statement line, a covenant result to a formula and a policy exception to its supplied rule version.

Automate collection, reconciliation, preparation and drafting. Keep lending decisions, payment/ledger actions, binding trade-finance actions, external filings and client communications behind explicit, separately authorised workflows. A tool must enforce the boundary; a sentence in a prompt cannot grant or enforce a permission by itself.

Default to original synthetic material. The repository should contain original templates and interfaces for authorised policies and market data, without copying proprietary bank documents or licensed rulebooks.

## Build sequence

| Milestone | Concrete result | Exit condition |
| --- | --- | --- |
| A: One vertical slice | One credit draft with calculations, evidence and editable output | Reproducible example and meaningful checks pass |
| B: Ten references | Ten distinct P0 workflows plus easy onboarding | Each satisfies the same workflow contract |
| C: Extension layer | Tested API/MCP and selected cloud/host adapters | Actual integration evidence; unsupported routes labelled |
| D: Expansion | Remaining 90 in batches of ten | Each batch retains the same quality gate |
| E: Release | Catalogue, downloads, documentation and contribution workflow | Clean-install checks and truthful coverage report |

This is an implementation order, not a claim that a whole 100-workflow platform is a weekend task. Domain review and target-tenant access may constrain some milestones more than coding does.

The Codex prompt preserves the 100-workflow objective, records unfinished work and resumes from the last accepted milestone. It should never treat context limits or absent cloud credentials as a reason to mark placeholders complete.

## Open source adoption

### Make the result visible

The README's first screen should show a useful output and a short description of who it helps. Lead with the credit memo, LC discrepancy register or relationship-review deck. Put technical architecture below the first successful-use path.

Create a short demonstration of one synthetic case, real before/after files, a searchable catalogue and versioned per-workflow downloads. A static catalogue can be hosted using a standard repository website; a publicly hosted live agent is optional and has a different cost and data model.

### Make contributions small and reviewable

Provide separate paths for:

- Domain experts to improve definitions, edge cases and review criteria.
- Template designers to improve editable documents.
- Engineers to add tools, renderers, connectors and deployment adapters.
- Evaluators to contribute synthetic cases and reproduce results.

Include a contribution template, maintainer expectations, issue forms and a clear licence. Ask a new workflow author for a useful artifact and expected result, not only an idea or a long prompt. Keep the core approachable so external contributors can understand a workflow without mastering every cloud service.

### Measure usefulness before popularity

Track successful first runs, time to first useful artifact, repeated use, meaningful contributions and reported defects. For opted-in live evaluations, measure cost and latency. Report actual observations, not estimated savings as achieved results.

Publish factual progress such as “100 workflows catalogued; 10 runnable references; these three host combinations verified.” Replace those counts as work is completed. An honest smaller release is easier to assess than a broad claim of automation with no reproducible evidence.

### A possible commercial path

Keep the templates and reference runtime open source. If users demonstrate demand, potential paid work includes connecting approved systems, adapting templates to an organisation's process, deployment support and maintaining private policy packs. This is a business hypothesis to validate, not evidence of willingness to pay or a reason to build a large enterprise control plane before people use the workflows.

## Files in this pack

- `CODEX_BUILD_PROMPT.md`: the complete implementation instruction.
- `catalogue.json` and `catalogue.csv`: all 100 structured use cases.
- `USE_CASE_CATALOGUE.md`: a readable catalogue generated from the same JSON.
- `PLATFORM_COMPATIBILITY.md`: current official-source notes and verification requirements.
- `ACCEPTANCE_CRITERIA.md`: the gate for a genuinely working workflow.
- `reference-spec/`: example credit-memo contracts and instructions, labelled as specification-only.

Start by giving Codex the complete build prompt and catalogue in a new or selected repository. Repository publication requires a chosen owner/name and appropriate account access; this pack itself has not been pushed or published.
