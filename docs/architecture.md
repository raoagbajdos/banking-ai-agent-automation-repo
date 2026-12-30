# Architecture and current capabilities

[Documentation index](README.md) · [Extension guide](guides/extending.md)

## Existing local execution

```mermaid
sequenceDiagram
    actor User as Banker or engineer
    participant CLI as Python CLI / local Node launcher
    participant Runner as Bounded Python runner
    participant Tool as Business function
    participant Render as Office / HTML renderer
    User->>CLI: Select ID and explicit deterministic mode
    CLI->>Runner: Input path and fresh local output directory
    Runner->>Runner: Validate schema; load instruction and template
    Runner->>Tool: Validated facts and supplied definitions
    Tool-->>Runner: Metrics, source references and checks
    Runner->>Render: Draft in a staging directory
    Render-->>Runner: Reopened editable artifacts
    Runner-->>User: Draft + result + evidence + run record
    Note over User,Runner: Human reviewer owns any banking decision
```

The Python runner owns orchestration. It validates JSON, loads the canonical instruction and
template, executes a bounded business function, renders local artifacts and validates results.
There is no planner swarm or workflow framework. In deterministic mode, prose is fixed or
verbatim from supplied records; no language model extracts, reasons over or drafts the material.

Inputs are typed contracts. Money is a decimal string, with explicit currency, units, entity
and period. Code uses Decimal and ROUND_HALF_UP for display; comparisons use unrounded values.
Credit facts are reconciled to a CSV and term definition. Other demonstrations accept structured
synthetic records and cite JSON pointers into the actual input file. They do not claim OCR.
Source and calculation lineage is stored separately from the document.

Runtime instructions, engineering guidance and skill entrypoints have different owners:
`instruction.md` is explicitly read by the runner; `AGENTS.md` guides maintainers; `SKILL.md`
guides a host using the bounded workflow. Manifests are this project's own versioned format.

Artifacts are created in a staging directory and released only after structural validation.
A failed calculation or renderer produces only a failed run record. Existing outputs are not
overwritten. This synchronous local runner supports bounded synthetic datasets; background
jobs, remote cancellation/resume, authenticated storage and long-running services are not implemented.

The standalone exporter bundles the same canonical calculation/rendering sources, plus a
strict supported subset of JSON Schema validation implemented with the standard library.
Unknown schema keywords fail export; no general JSON Schema compliance claim is made.
The developer runner uses jsonschema instead. Both paths are exercised against original fixtures.
Exported scripts require documented preinstalled Office libraries and do not install packages,
access networks or rely on the monorepo. Schema generation uses Pydantic only in developer tooling.

## Packaging and host boundaries

```mermaid
flowchart TB
    subgraph Existing[Existing source and local products]
        P[Canonical workflow packages] --> C[Shared Python core]
        C --> L[Local CLI and private Node launcher]
        P --> X[Personal skill exporter]
        C --> X
        X --> Z[Standalone skill ZIP]
        L --> D[Editable drafts and evidence]
    end
    Z -. tenant testing required .-> M[Microsoft 365 Copilot]
    C -. host adapter required .-> F[Microsoft Foundry]
    C -. host adapter required .-> A[Bedrock / AgentCore]
    F -. publishing and channel tests required .-> T[Teams chat agent]
    D --> S[Manual sharing through approved location]
```

Solid arrows are implemented local routes; dashed arrows are unverified or unimplemented
host work. Sharing a draft is independent of deploying a conversational agent.

## Source responsibilities

| File/module | Responsibility |
| --- | --- |
| `inputs.py`, package input schemas | Validated fact contracts |
| `credit.py`, `workflows.py` | Deterministic arithmetic and bounded matching/checking |
| `contracts.py` | Typed observable result/evidence/run contracts |
| `runner.py` | Local sequencing, source versions, staging and failures |
| `artifacts.py`, `render.py` | Editable renderers and structural checks |
| `exporter.py`, `portable.py`, `schema_subset.py` | Separate personal-skill product contract |
| `discovery.py`, `cli.py` | Inventory, explicit capabilities and local entrypoints |
| `site.py` | Static task catalogue and actual synthetic downloads |

## Capability evidence

| Capability | Observed local support | Limits |
| --- | --- | --- |
| Calculations and matching | Ten P0 plus eight treasury/trading functions; independent oracles | Synthetic definitions, pending domain review |
| DOCX / XLSX / PPTX / HTML | Generated and reopened | Full visual/pagination acceptance pending |
| Workbook formulas | Trusted formulas with checked Python caches | External recalculation after edits unverified |
| PDF | Explicit unavailable capability | No configured converter |
| Personal skill ZIP | Deterministic export and isolated execution | Tenant installation unverified |
| SOP retrieval | Local entity/role/date filtering | No authenticated tenant/deal entitlement service |
| Model invocation | Unavailable; live mode fails | No configured/evaluated provider |
| Foundry / AWS AgentCore | Unimplemented | No accounts, model deployment, IAM or runtime target supplied |
| API / MCP | Planned in milestone C | No service or supported transport advertised |
| External actions | Absent | Must add backend authorisation and replay protections before any effects |

No default telemetry, cloud infrastructure or public artifact links are created.


## Treasury, trading and document configuration

The additive [catalogue migration](../catalogue/README.md) preserves the ordered original 100
identities. Inventory, catalogue display and distribution checks derive their counts from active
rows and complete packages. Independent tests require the eight new implementations and the
measured 104 entries / 18 demos / 86 specifications.

```mermaid
flowchart LR
    A[Strict market input contracts] --> B[Treasury or trading functions]
    B --> C[Decimal calculations and evidence]
    C --> D[Shared Office renderers]
    E[Validated local JSON branding] --> D
    D --> F[Editable files and separate run records]
    F --> G[Labelled HTML content previews]
```

`market_inputs.py` validates developer-side inputs; `workflow_registry.py` supplies the standalone
handler closure. Runtime modules use standard-library contracts plus documented Office libraries;
branding adds no Pydantic/YAML/network requirement. `branding.py` validates local PNG paths,
text and colours. `artifacts.py` and the separate credit renderer both apply the profile. Brand
identity is recorded in run versions while financial results and review decisions remain identical.
[Native masters](../templates/README.md) are manual editable starting points. Python and bundled
Markdown control future output generation; editing an Office master does not change the runner.
