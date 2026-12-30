# Banking Agent Kit

Choose a banking task, try an original synthetic example, produce an editable draft,
inspect its evidence and adapt the workflow to your organisation.

**Current experience:** ten local, deterministic banking demonstrations with editable Word,
Excel, PowerPoint and HTML drafts, source-linked metrics and separate evidence registers.
No cloud key is needed. This is a draft aid; an accountable credit officer owns every lending decision.

The Northbridge example yields GBP **45,000,000** net debt, **2.50x** net leverage,
**5.00x** interest coverage and **0.50x** headroom against its supplied fictional term.
Passing that comparison does not establish overall covenant compliance.

## Try an example

Requires Python 3.10+ and [uv](https://docs.astral.sh/uv/). From this checkout:

```sh
uv sync --locked
uv run banking-agent demo 032 --mode deterministic
```

Open `runs/credit-demo/credit-memo.docx`, `evidence.json` and `result.json`.
Use a new `--output` directory to repeat a run; existing results are preserved.
The fixture requests a PDF: without an installed/configured converter, the run explicitly
reports a partial draft and delivers DOCX. No PDF conversion is claimed.

## Use in Copilot

Build a self-contained personal-skill ZIP:

```sh
uv run banking-agent export-skill 032 --output dist/032.zip
```

All ten P0 ZIPs have passed isolated local execution with documented Office libraries,
without the monorepo, Pydantic or jsonschema. Personal skill packaging and installation
are separate contracts. No Copilot tenant has been tested.
Premium and tenant eligibility must be checked; Information Barriers tenants are excluded by
the [current Microsoft skill guide](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills).
No tenant installation, plugin or Copilot Studio solution is claimed available.
See [the Copilot route](docs/copilot.md).

## Extend and deploy

Business rules live in `src/banking_agents/credit.py` and `workflows.py`; runtime instructions and original fixtures
are in [the credit package](agents/credit-risk-underwriting/credit-memorandum-drafting/README.md).
The local runner accepts a typed JSON input with a bounded local CSV and term definition.
There is no remote retrieval, external action or live model adapter. Selecting live mode fails clearly.
Foundry, AWS, API and MCP routes remain planned, with host evidence tracked separately.

| Coverage | Current status |
| --- | --- |
| Catalogue | 100 specified use cases, ten departments |
| Runnable synthetic workflows | 10 P0 demos with checked artifacts; 90 catalogue-only |
| Live model / working agents | 0 evaluated |
| Verified host integrations | 0 |
| Human domain review | Pending |
| Ten-minute first-use target | Proposed; not observed with a non-engineer |

See [STATUS](STATUS.md), [PLAN](PLAN.md), [engineering report](REPORT.md) and
[acceptance criteria](ACCEPTANCE_CRITERIA.md). The original build pack remains preserved.
No default telemetry. Examples are fictional; do not put client files in the repository.

## Browse tasks and inspect real outputs

```sh
uv run banking-agent build-site --output dist/site
```

Open `dist/site/index.html` in a browser; search tasks or filter department, input/output format,
maturity and exercised local host. Each demo links its actual editable output and evidence.
For a checked-in example, open [the credit memo](examples/outputs/032/credit-memo.docx)
and [structured result](examples/outputs/032/result.json).
The page distinguishes all 90 unimplemented specifications and never substitutes mock output for them.

Implemented P0 IDs: **001, 008, 012, 021, 022, 027, 031, 032, 033, 091**.
See [first use](docs/quickstart.md), [architecture](docs/architecture.md) and [contributing](CONTRIBUTING.md).
Original implementation/templates use Apache-2.0; see LICENSE and NOTICE for scope.
