# Banking Agent Kit

Choose a banking task, try an original synthetic example, produce an editable draft,
inspect its evidence and adapt the workflow to your organisation.

**Current experience:** a local, deterministic credit-memo demonstration for a fictional
industrial borrower. It produces a Word memo, source-linked metrics and an evidence register.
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

Personal skill packaging and installation are separate contracts. No Copilot tenant has been tested.
Premium and tenant eligibility must be checked; Information Barriers tenants are excluded by
the [current Microsoft skill guide](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills).
No install button, plugin or Copilot Studio solution is claimed available.

## Extend and deploy

Business rules live in `src/banking_agents/credit.py`; runtime instructions and original fixtures
are in [the credit package](agents/credit-risk-underwriting/credit-memorandum-drafting/README.md).
The local runner accepts a typed JSON input with a bounded local CSV and term definition.
There is no remote retrieval, external action or live model adapter. Selecting live mode fails clearly.
Foundry, AWS, API and MCP routes remain planned, with host evidence tracked separately.

| Coverage | Current status |
| --- | --- |
| Catalogue | 100 specified use cases, ten departments |
| Runnable synthetic workflows | Credit memo implemented; verification in STATUS.md |
| Live model / working agents | 0 evaluated |
| Verified host integrations | 0 |
| Human domain review | Pending |
| Ten-minute first-use target | Proposed; not observed with a non-engineer |

See [STATUS](STATUS.md), [PLAN](PLAN.md), [engineering report](REPORT.md) and
[acceptance criteria](ACCEPTANCE_CRITERIA.md). The original build pack remains preserved.
No default telemetry. Examples are fictional; do not put client files in the repository.
