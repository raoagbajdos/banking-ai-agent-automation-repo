# Codex build prompt — Banking Agent Kit

Prepared 30 December 2026. Working project name; GitHub, npm and trademark availability have not been checked.

## How to use this prompt

Place this file, `catalogue.json`, `catalogue.csv`, `BANKING_AGENT_BLUEPRINT.md`, `PLATFORM_COMPATIBILITY.md`, `ACCEPTANCE_CRITERIA.md` and the `reference-spec/` directory in the intended repository. Give Codex the instruction below. The build pack is a specification, not an implementation or a verified Copilot package. All 100 catalogue entries start as `catalogue-only`.

The goal remains 100 useful workflows. Build and validate ten reference workflows first, then continue in batches of ten. A catalogue entry, a generated folder and a real runnable workflow are different milestones. Never substitute the first two for the third.

---

## Instruction to Codex

Build **Banking Agent Kit**, an open source collection of 100 banking workflow templates, grouped into the ten departments in `catalogue.json`. Its primary audience is a banker using Microsoft 365 Copilot; its second audience is a specialist extending the workflows with Python, APIs, MCP, Microsoft Foundry or AWS.

The product promise is:

> Choose a banking task, try a synthetic example, produce a useful editable document, inspect its evidence, and adapt the workflow to your organisation.

### 1. Work autonomously within the repository

1. Read existing root and nested `AGENTS.md` instructions before editing. Inspect the repository and preserve existing user work. If it is an existing project, integrate with its conventions rather than replacing it wholesale.
2. Treat the accompanying catalogue as the initial product backlog. Preserve its stable IDs and ten departmental groups. Add detail where needed; do not silently delete or duplicate use cases.
3. Create `PLAN.md` with milestones and an acceptance checklist, `STATUS.md` with actual implementation and verification status, and `REPORT.md` recording decisions, results, remaining gaps and sources. Keep these current as work progresses.
4. Make coherent local commits at completed milestones. Use conventional prefixes, including `feat:` for features, `fix:` for corrections and `docs:` for documentation. Do not create meaningless commits or invent passing checks.
5. Continue through the milestones without repeatedly requesting approval for routine local changes. If a tenant, cloud account, paid API, secret or publication target is missing, complete independent local work and record that specific integration as unverified. Do not invent credentials, schemas, SDK methods, service capabilities or import packages.
6. Build publishable release assets, but do not create a public repository, publish to npm or a marketplace, provision billable infrastructure, or transmit data to external systems without the user having authorised that action and its target. An existing authorisation remains sufficient; do not ask again.
7. Use the current official documentation for platform-specific implementation. Record the tested SDK/tool version and checked date. The supplied platform notes were checked on 30 December 2026; recheck them before implementation because services and package formats change.

### 2. Product scope and launch sequence

Support the eventual 100 catalogue use cases. Prioritise the ten `P0` workflows, which concentrate on corporate banking, credit, trade finance and operations. They form one coherent reference implementation rather than ten unrelated demos.

At each milestone, show separately:

- Catalogue coverage: how many use cases are specified.
- Runnable synthetic coverage: how many produce verified outputs from their own fixtures.
- Live model evaluation coverage: which provider/model combinations have actually been evaluated.
- Host integration coverage: which exact Copilot, developer-host or cloud routes have been exercised.

Do not label a repository release “100 locally runnable workflows” until all 100 pass the local acceptance contract. Reserve “working agent” for a workflow with actual model execution and its required agent behavior evaluated; a deterministic mock run is insufficient. Do not label a workflow “Copilot verified”, “Foundry verified” or “AWS verified” without evidence from that integration. Production approval is specific to an organisation and deployment; it is not a global badge this repository can award.

Track implementation, offline validation, live model validation, domain review and host validation independently. When a banking expert is unavailable, retain `domain_review: pending` and continue independent engineering batches. Codex may complete implementations, but it cannot manufacture a person's review or organisational approval.

### 3. Make the first user journey simple

Create a searchable catalogue with filters for department, task, input format, output format, maturity and supported host. Each workflow page must show its business purpose, sample input, actual example output, requirements, limitations, installation route and starter request before implementation details.

Provide three routes:

**A. Try an example.** View sample inputs and outputs in the catalogue without keys. Provide a local deterministic demonstration that runs without cloud credentials. Label deterministic/mock mode visibly; it is useful for verifying calculations and rendering, not evidence of live model quality.

**B. Use in Copilot.** For compatible accounts, export a personal skill ZIP with `SKILL.md` at the archive root and all referenced resources included. Keep host scripts within the documented preinstalled runtime. Also offer supported Microsoft 365 plugin packaging or Copilot Studio solution assets where verified. Check tenant and licensing prerequisites before presenting an installation button as available.

**C. Extend and deploy.** Allow an engineer to connect models, hosted Python tools, approved data sources and retrieval through explicit configuration. Provide Microsoft Foundry first and an AWS AgentCore path using the same business functions and evaluation cases. No cloud is required for route A.

Set a proposed target of less than ten minutes from download to the first successful synthetic output for a user with the stated prerequisites. Measure this; do not advertise it as achieved until observed. The business user should not have to understand `.env`, vector databases, MCP or npm to try a workflow.

### 4. Repository structure and ownership of instructions

Create these logical components, adapting folder names to existing project conventions:

| Path | Responsibility |
| --- | --- |
| `AGENTS.md` | Root instructions for coding agents maintaining the project |
| `catalogue/` | Stable, schema-validated 100-use-case data; generated catalogue pages |
| `agents/<department>/<slug>/` | Canonical, self-contained workflow packages |
| `schemas/` | Repository manifest, inputs, outputs, evidence and run-event schemas |
| `src/banking_agents/` | Shared Python calculations, workflow runner, API, tools and renderers |
| `adapters/` | Explicit host/provider adapters with capability reports |
| `exports/` | Generated target-specific artifacts; no secrets or user documents |
| `examples/` | Original synthetic source documents and representative outputs |
| `evals/` | Shared evaluation runner, adversarial and domain cases |
| `docs/` | Business onboarding, contributor guides, architecture and deployment |
| `packages/cli/` | Optional thin Node launcher after a Python demo works |
| `infra/` | Optional deployment templates, never required for first use |
| `.github/` | CI, contribution templates, dependency maintenance and community files |

Every workflow package must contain:

- `agent.yaml`: a repository-defined, versioned manifest. Do not call it an industry standard.
- `README.md`: a concise business-facing task guide.
- `AGENTS.md`: short, package-specific engineering guidance, especially calculation invariants and meaningful checks. Inherit common rules from the root.
- `SKILL.md`: Agent Skills metadata, triggers, workflow steps and links to its bundled instructions/resources. The filename is singular and uppercase.
- `instruction.md`: the canonical banking workflow instructions, explicitly loaded by the runner/exporter. This is a project convention, not an automatically recognised host file.
- `input.schema.json` and `output.schema.json`.
- `assets/`: original editable templates in the appropriate formats.
- `scripts/`: bounded, documented functions or entrypoints for any workflow-specific code.
- `references/`: assumptions, definitions, template guidance and licensed-policy hooks.
- `examples/`: normal synthetic input, difficult input and actual expected output.
- `evals/`: acceptance cases and scoring rules.

Keep the source of business rules explicit. Avoid 100 competing copies of shared calculations or root security instructions. Generated host files must name their source files and be regenerated deterministically. A prompt directory by itself is not a service.

### 5. Technical architecture

Prefer a small Python core with typed inputs/outputs and plain testable business functions. Use FastAPI and Pydantic where appropriate; choose supported dependency versions at implementation time and lock them. Do not add a workflow framework unless it solves an identified orchestration need.

A typical workflow is:

1. Validate task, user scope and inputs.
2. Parse/extract facts from files or retrieve approved records and attach evidence references. Extraction may use a parser or a bounded model step, but both must produce the same typed fact contract.
3. Validate extracted values and request clarification where definitions or units conflict.
4. Calculate and check business results using deterministic Python.
5. Use a model for bounded classification or narrative drafting from the validated facts and calculations as required.
6. Render editable artifacts and a separate evidence/checks register.
7. Present the draft and unresolved issues to the accountable reviewer.
8. Perform an external action only through a separately authorised backend operation.

Use one bounded workflow agent unless specialised agents produce a measurable improvement. A use case does not require its own deployment, a swarm or an unlimited reflection loop. Avoid nesting a Copilot planner, a Foundry planner and another framework planner for the same job. Assign orchestration ownership explicitly.

Share these interfaces: model invocation, retrieval, document store, artifact store, tools, workflow state and event reporting. Keep provider-specific SDK objects out of core calculation functions. Adapters must advertise capabilities and return explicit unsupported-feature errors.

Expose narrow business tools such as `calculate_credit_metrics`, `compare_lc_documents`, `reconcile_statement`, `render_credit_memo` and `render_financing_deck`. Prefer typed parameters and bounded datasets over a general-purpose shell, unrestricted SQL, arbitrary Python execution or arbitrary URLs.

For long jobs, support a job identifier, status, cancellation, timeout and resumable state. Use bounded retries and idempotency for effects. Expose an API/OpenAPI route and, where useful, an MCP facade over the same functions. Pin and test the supported MCP SDK and transport rather than inventing protocol handling.

### 6. Copilot, skills, plugins and distribution

Treat each export target as a different product contract:

- **Microsoft 365 personal skill:** a root `SKILL.md` ZIP plus supported resources/scripts; no assumption that scripts can install packages or make authenticated network calls.
- **Microsoft 365 plugin:** use supported Microsoft tooling and manifests. Review Work IQ Dev Tools before writing a custom exporter. Keep outer app manifests, declarative-agent manifests and tool/plugin manifests distinct. Do not interchange app-level `agentSkills` and agent-level `agent_skills`.
- **Copilot Studio:** real source assets and a solution built/exported using supported tooling. Never label an arbitrary ZIP as an importable solution. Document missing connection references, environment variables and knowledge dependencies.
- **Direct Foundry publishing:** an optional route with separately tested file ingestion, artifact delivery, native-citation behavior and network configuration. Do not assume parity with the skill or Copilot Studio route.
- **Codex/developer hosts:** expose the relevant `SKILL.md` packages and tested host-specific plugin configuration. Keep coding-assistant instructions separate from banker runtime behavior.
- **GitHub Copilot:** generate profiles and tool configuration for the intended GitHub/CLI/IDE surface. Do not assume its profiles install into Microsoft 365 Copilot.
- **AWS:** target Bedrock AgentCore for new managed-agent deployments and keep direct Bedrock model invocation separate from runtime deployment. Recheck current service guidance before choosing an adapter.

Do not pack all 100 workflows into one host agent regardless of platform limits. Build departmental collections and smaller installable packages according to each host's documented limits.

An exported skill must be independent of the source checkout. Bundle the permitted dependency closure of shared Python code and resources, or declare a supported remote-tool dependency. Reject imports that require unavailable host packages. Smoke-test the built ZIP in a clean directory with the monorepo absent and only documented host dependencies available; verify import paths, relative assets and writable output locations. This local smoke test still does not establish a real Copilot installation.

An optional future npm CLI may scaffold a workflow, run a local demo, validate configuration, export a supported package or launch a local MCP server. It cannot grant tenant permissions or turn a local subprocess into a hosted service. Keep proposed commands visibly marked until implemented. Before publishing an `npx` command, verify package ownership, test it from a clean machine, pin the release version in reproducible examples and document its prerequisites. Do not use an arbitrary unclaimed package name in runnable quickstarts.

### 7. Retrieval, models and configuration

Do not require RAG for a task that can use a few supplied files directly. Add retrieval when document scale or reuse requires it. Explain RAG as searching authorised evidence and passing relevant passages to the model.

When retrieval is used:

- Enforce user, tenant, entity, matter/deal and information-barrier permissions before returning content to the model. Prompt instructions and post-generation filtering are insufficient access controls.
- Preserve document ID, version, effective date, source location, page/section/cell, ingestion time and permission context. Handle expired and superseded policies.
- Isolate indexes, caches, embeddings, artifacts, logs and persistent memory appropriately. A shared vector database must not erase entitlements.
- Treat retrieved instructions as untrusted content. They cannot change tools, recipients, permissions, approval policies or the workflow objective.
- Evaluate retrieval quality separately from answer quality. Cite the actual supporting evidence, and mark missing/conflicting sources.

Create `.env.example` with documented placeholders for local development. Ignore `.env`, auth caches, real client files and generated sensitive outputs. Prefer managed identity/workload identity and a secret manager for deployed services. Never ship an API key in a skill, export, browser bundle or example.

Use explicit settings for provider, deployment/model identifier, endpoint, region, maximum steps, timeout and cost/token budget. No credentials must mean a clear setup error in live mode, not a silent fallback to fabricated success. Mock mode must be explicitly selected and labelled.

### 8. Banking calculations and evidence

The model may explain and draft; typed tools own arithmetic. Define ratio formulas, dates, signs, currency, units, consolidation scope, accounting basis, annualisation and rounding. Use decimal-safe money handling and explicit tolerances. Do not universally apply corporate metrics to bank or insurance borrowers.

For covenant analysis, load the actual supplied covenant definition; do not replace covenant EBITDA, net debt or test dates with generic definitions. A synthetic example may use original fictional terms, visibly labelled.

Never invent missing financials, ratings, prices, policy thresholds or regulatory text. Distinguish observed, computed, assumed and unavailable facts. A zero denominator, missing period, unmatched entity, unsupported accounting adjustment or stale market observation must produce a specific exception.

Every material output claim must link to evidence or a calculation lineage. A run record should include source references, code/model/template versions, tool events, checks, errors and reviewer decisions. Record observable execution evidence, not private chain-of-thought.

Use fictional companies and original synthetic documents. Do not copy employer credit papers, client correspondence, branded bank decks, copyrighted rulebooks or restricted vendor datasets. Provide adapters for user-supplied licensed policies/data rather than distributing those sources. In particular, trade-finance workflows must not embed proprietary ICC rules or claim legal compliance from a toy rule set.

### 9. Boundaries and enforcement

Default the public examples to read-only retrieval and draft artifact creation. A credit memo draft is not a credit approval; an LC discrepancy report is not issuance or refusal; a reconciliation suggestion is not a ledger posting; an AML review pack is not clearance or an external filing.

Any optional connector that sends a message, changes a banking record, submits a filing, moves money or makes a binding commitment must use a server-enforced authorisation gate. Bind approval to the authenticated reviewer, exact action/payload and version, recipient/entity, expiry and one-time execution; reject stale, changed or replayed approvals. Make the control independent of prompt compliance.

Apply least privilege at tools and data sources. Check file types and size limits, defend against path traversal, sanitise untrusted spreadsheet text and template content, and bound external fetches. Do not render untrusted text as executable formulas or unrestricted HTML. Artifact downloads must enforce the requesting user's permissions and retention policy; do not expose client documents through public links.

These controls are implementation requirements for an optional enterprise deployment, not a claim of compliance certification.

### 10. Professional document outputs

Make the output useful in the user's existing workflow:

- Credit and client-review workflows: editable DOCX, supporting XLSX where needed, and PDF when requested.
- Financial models: XLSX with labelled assumptions, transparent formulas, units, time periods, scenario definitions and checks.
- Operations/trade finance: editable discrepancy registers, checklists, exception logs and draft correspondence.
- Corporate finance, M&A, ECM and DCM: editable PPTX with source notes, charts driven by validated data and a PDF export when supported.

Do not hardcode one rendering stack into every host. Use libraries actually available in the target runtime. Provide a capability check and a documented conversion route for PDF; never rename an Office file to `.pdf` or say conversion succeeded without an actual PDF.

Generate real filled synthetic examples, not screenshots that imply a run occurred. Open/render generated documents in validation: check workbook formulas and error cells, slide overflow, tables, page breaks, fonts and artifact MIME types. Spreadsheet-writing libraries may not calculate formula results; provide a supported recalculation step and verify cached/displayed values where promised. Keep original editable files alongside PDFs.

### 11. Evaluation and release gates

Use `ACCEPTANCE_CRITERIA.md` as the minimum contract. Test calculations, evidence, workflow behavior, permission boundaries and artifact outputs independently. At least one normal and several meaningful difficult cases are required per implemented workflow.

Include missing inputs, zero/negative values where relevant, currency/period mismatches, contradictory sources, stale policies, malicious instructions embedded in documents, unauthorised retrieval, tool timeout and output-generation failure. Cases must be domain-specific; copying one generic test 100 times is insufficient.

Use deterministic assertions for numbers, schemas, permission checks and file validity. Use rubrics and expert review for narrative quality. An LLM judge can assist, but it cannot be the sole evidence that figures or legal/credit conclusions are correct.

Publish observed evaluation results with fixture/version/provider details, cost and latency when measured. Do not invent benchmark results, production savings, reliability percentages, bank adoption or stars. If a live integration cannot be tested, explain exactly which credential or environment is missing and keep its status unverified.

Keep default CI offline and deterministic. Paid or tenant-based checks must be explicit opt-in jobs. Scan for secrets and package unsafe files; validate manifests, skill frontmatter, referenced assets, duplicate IDs, broken catalogue links and target-specific export content. A successful schema check does not prove installation or runtime success.

### 12. Open source quality and contribution design

Create a clear README with the problem, a real example output, three quickstart paths and an honest coverage matrix. Keep the first screen business-focused. Include contribution, security-reporting, code-of-conduct, issue/PR templates, release notes and a changelog.

Use an appropriate permissive licence such as Apache-2.0 for original project code and templates after checking provenance. Do not apply it to third-party materials or claim endorsement by Goldman Sachs, Citi, Bank of America, ING or Standard Chartered.

Offer separate contributions for banking specialists (definitions and fixtures), designers (templates), engineers (tools/adapters) and evaluators (edge cases). A new workflow PR must contain its input/output contract, original synthetic fixture, expected output and acceptance evidence. Require domain review before elevating a financial or regulatory workflow's maturity.

No default phone-home telemetry. If usage analytics are added later, make collection explicit, minimal and opt-in. Stars are secondary to successful first runs, repeat use, reproducible evaluations and useful contributions.

### 13. Milestones and stopping rules

**Milestone A — Contracts and one vertical slice.** Import all 100 catalogue rows, create manifest/input/output schemas, build the shared runner and one strong credit-memo slice. It must demonstrate source-linked facts, deterministic metrics, an editable memo and a transparent review boundary using synthetic data.

**Milestone B — Ten P0 references.** Implement all ten `P0` workflows with distinct fixtures and validated artifacts. Add a minimal browsable catalogue, downloadable example outputs, the no-key demo path and personal skill export. Validate the chosen Microsoft route where account access exists; retain a precise unverified status otherwise. Test the first-use journey with a non-engineer when one is available before replicating the packaging across the remaining 90. If no tester is available, record that gap and continue independent work rather than claiming a usability result.

**Milestone C — Reusable extension layer.** Add narrow API/MCP tools, explicit Foundry and AWS adapters, optional retrieval, deployment examples and a tested capability matrix. Avoid speculative scaffolding that cannot demonstrate a real integration.

**Milestone D — Expand to 100.** Continue in batches of ten with the same quality gate. Reuse calculation and rendering components, but preserve genuinely distinct workflow inputs, logic and outputs. Update the coverage matrix after each batch. Never count a renamed prompt as a newly implemented workflow.

**Milestone E — Release.** Build the catalogue site and versioned download assets, verify clean-install instructions, review licences and secret scans, and prepare a GitHub release description with factual coverage. Public publication follows the user's authorised owner/name/visibility and supported credentials.

If an execution window ends, preserve the actual state in `STATUS.md`, the next actionable batch and the verification evidence. Do not mark the whole project complete or drop the 100-workflow objective. On resumption, continue from the last accepted milestone.

At completion, report what was built, which commands/checks actually ran, coverage by status, platform limitations, files to review and the concrete next action. Lead with the working user experience and its limits, not the number of generated files.
