# Engineering report

## Provenance and decisions

2026-12-30: the workspace contained the original design/build pack and no Git repository or application.
Initialised local Git to support the requested milestone commits. Preserve the build pack as supplied;
canonical implementation goes beside it. No remote is configured and no publication authorised.

Choose a small Python runner, schema validation, Decimal calculations and editable Office artifacts.
No framework planner, external action connector, remote retrieval or telemetry is required for the first slice.
Do not claim PDF conversion unless a converter actually produces and validates a PDF.

The supplied credit fixture and template are identified as original synthetic material in the build pack.
New code and templates are original contributions. Licence scope excludes dependencies and externally
supplied licensed policies; domain review remains pending.

## Official sources checked 2026-12-30

- [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/): strict structured contracts; exact resolved versions recorded by `uv.lock`.
- [python-docx](https://python-docx.readthedocs.io/en/latest/): editable Word generation, version 1.2.0.
- [Agent Skills specification](https://agentskills.io/specification): name/description and bundled resource rules.
- [Microsoft personal skills](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills): root SKILL.md ZIP, Premium prerequisite, Information Barriers restriction, runtime packages only and no authenticated network calls. Documentation access is not installation verification.

## Verification

Milestone A: `uv run pytest -q` — 21 passed. The first run found an evidence-ID ordering
difference; source IDs have set semantics, so assertions now check sets separately while
preserving the independent expected formula/value oracle. No arithmetic oracle was changed.

`uv run banking-agent validate` checked 100 preserved IDs, ten groups and one complete source package.
`uv run banking-agent demo 032 --mode deterministic --output examples/outputs/032` generated
an actual DOCX and evidence/result/run JSON. DOCX reopened with python-docx; table values and
ratio text checked. The requested PDF is explicitly unavailable; result status is partial.
No visual pagination, human domain, extraction-model or host acceptance is inferred from reopening.

Tested locally with Python 3.10.8, uv 0.13.13, Pydantic 2.14.4, python-docx 1.2.0,
jsonschema 4.26.0, PyYAML 6.0.5 and pytest 9.2.0. All transitive versions and hashes are locked.

## Remaining objective

Complete milestones A–E in PLAN.md. Integrations requiring missing accounts stay unverified while
independent local work proceeds. Do not infer domain acceptance, host support or model quality from local tests.
