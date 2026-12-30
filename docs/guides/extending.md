# Extend a workflow

[Documentation index](../README.md) · [Developer setup](development.md) · [Architecture](../architecture.md)

Start with the smallest change that meets the banking task. A different prompt alone does
not make a distinct implemented workflow. The Python code owns arithmetic, typed facts,
evidence and artifact generation; a future model may provide bounded extraction or drafting.

## Change a synthetic example

1. Choose a package from the [workflow directory](../../agents/README.md).
2. Copy its `examples/` folder outside the repository and edit within `input.schema.json`.
3. For credit memo 032, keep `input.json`, the source CSV and `terms.json` consistent.
4. Run against a new output directory and inspect both the document and evidence.

```sh
uv run banking-agent demo 032 --mode deterministic --input /absolute/path/to/synthetic/input.json --output runs/custom-example-01
```

The input path is a placeholder for your copied fixture. Do not edit expected results merely
to make a changed formula pass. Calculate the independent expected values from the supplied definition.

## Change business logic or an output template

| Concern | Canonical source |
| --- | --- |
| P0 typed inputs | [inputs.py](../../src/banking_agents/inputs.py) |
| Credit calculation and CSV/term reconciliation | [credit.py](../../src/banking_agents/credit.py) |
| Other P0 business functions and dispatch | [workflows.py](../../src/banking_agents/workflows.py) |
| Treasury/trading input models | [market_inputs.py](../../src/banking_agents/market_inputs.py) |
| Treasury and trading functions | [treasury.py](../../src/banking_agents/treasury.py), [trading.py](../../src/banking_agents/trading.py) |
| Structured results, evidence, events | [contracts.py](../../src/banking_agents/contracts.py) |
| Shared Office/HTML renderers | [artifacts.py](../../src/banking_agents/artifacts.py) |
| Credit Word renderer | [render.py](../../src/banking_agents/render.py) |
| Package business rules and section order | Each package's `instruction.md` and `assets/` |

Read the package `AGENTS.md`. Define units, period, entity, sign convention, rounding,
denominators and tolerances before changing arithmetic. Preserve reported and adjusted measures.
When changing a definition, update its manifest version and banking instructions, independent
oracles and meaningful edge cases together. Keep domain review pending until a specialist reviews it.

Regenerate derived schemas after changing typed contracts:

```sh
uv run python scripts/generate_schemas.py
uv run python scripts/generate_schemas.py --check
uv run pytest -q
uv run banking-agent validate
```

Credit 032's input schema, the repository manifest schema and the catalogue schema remain
hand-authored. Edit them deliberately; the generator does not replace them.

## Implement another catalogue entry

Use one of the remaining 86 unimplemented IDs from [the active catalogue](../../catalogue/catalogue.json).
The validator preserves the ordered original 100 identities. The [additive migration](../../catalogue/README.md)
permits validated new IDs without renumbering that immutable core.

1. Define a distinct objective, named reviewer, source permissions and editable deliverable.
2. Create `agents/<department-slug>/<catalogue-slug>/` with all files required by
   [the acceptance contract](../../ACCEPTANCE_CRITERIA.md).
3. Add a strict input model, a bounded business function, source-linked entries/metrics and
   an explicit handler. Add original normal/difficult fixtures with independently derived expectations.
4. Register the handler through `workflow_registry.py` and the input model through `input_registry.py`, using the stable ID.
   The credit route 032 is intentionally separate because it reconciles distinct source files.
5. Declare actual implemented function names in `agent.yaml`; nonexistent functions fail validation.
   Keep supported hosts empty until that exact host route is exercised.
6. Add tests for its meaningful domain failures, render/reopen its actual artifacts, regenerate
   schemas and run the full checks below. Update coverage and the catalogue implementation status.
7. Check the standalone dependency closure before offering a skill ZIP. Shared exported modules
   may import only the declared standard-library and documented host libraries.

```mermaid
flowchart LR
    A[Existing catalogue ID] --> B[Definitions and contracts]
    B --> C[Independent synthetic oracle]
    C --> D[Bounded business function]
    D --> E[Evidence and editable artifact]
    E --> F[Domain-specific difficult cases]
    F --> G[Offline demo status]
    G --> H[Separate domain and host review]
```

Do not rerun the archived initial authoring scripts over packages; they are historical
bootstrap material, not a supported scaffold command.

## Introduce a model or a cloud host

There is no provider implementation in this release. Do not set an environment variable and
assume that live mode now works. Use [Foundry](foundry.md) or [AWS](aws.md) as an integration plan.
Keep provider clients out of calculation functions and place provider-specific code under `adapters/`.

Define the boundary before implementing it:

- Model input: validated, authorised facts and their actual evidence locators.
- Model output: bounded typed extraction/classification or draft text, validated before use.
- Configuration: provider, deployment/model ID, region/endpoint, timeout, token/cost and step budgets.
- Failure: explicit unsupported/setup/timeout/partial result; no silent deterministic fallback.
- Evaluation: exact provider/model/version, fixtures, narrative rubric, cost/latency when measured.
- Effects: a separately authenticated backend approval gate before any message, posting or filing.

The existing runner synchronously handles bounded local inputs. Long jobs, authenticated retrieval,
artifact retention and cancellation/resume need real implementation before being advertised.

## Finish the change

```sh
make check
uv run python scripts/evaluate.py
uv run python scripts/smoke_exports.py
```

Review actual documents and keep implementation, offline, model, domain and host statuses separate.
See [contributing](../../CONTRIBUTING.md) for the PR evidence expected from each contributor.

For native-master, branding and featured-renderer changes, follow the regeneration procedure in
[CONTRIBUTING.md](../../CONTRIBUTING.md). [Templates](../../templates/README.md) are editable
manual starting points; future outputs use Python renderers and the selected JSON brand profile.
