# Banking Agent Kit

**Choose a banking task. Produce an editable draft. Inspect its evidence.**

Eighteen original synthetic workflow demonstrations cover treasury, trading, credit, corporate
banking, operations, trade finance and KYC. They run locally without cloud keys and produce Word, Excel,
PowerPoint or HTML drafts with calculation lineage and an evidence register.

**Engineering preview:** 104 catalogue entries; 18 deterministic demos; 86 specifications.
No live-model agent, cloud deployment or Copilot/Teams installation has been verified.
An accountable banking professional reviews every output. [Current evidence and limits](STATUS.md).

![Actual treasury catalogue filtered to deterministic demonstrations](docs/screenshots/treasury-catalogue.png)

[Treasury and trading walkthrough with exact commands](docs/guides/treasury-trading.md).
Build this view with `uv run banking-agent build-site --output dist/catalogue`.

## Start here

| You want to… | Follow this guide |
| --- | --- |
| Try an example or run a workflow | [Using the workflows](docs/quickstart.md) |
| Choose among the implemented tasks | [Workflow directory](agents/README.md) |
| Change a fixture, add a workflow or connect a model | [Extension guide](docs/guides/extending.md) |
| Install a personal skill in Microsoft 365 Copilot | [Copilot guide](docs/copilot.md) |
| Adapt the Python code for Microsoft Foundry | [Foundry guide](docs/guides/foundry.md) |
| Adapt it for Amazon Bedrock and AgentCore | [AWS guide](docs/guides/aws.md) |
| Share outputs, skills or a hosted agent through Teams | [Teams guide](docs/guides/teams.md) |
| Launch through a locally packed npx command | [Node / npx guide](packages/cli/README.md) |
| Understand the design and trust boundaries | [Architecture and diagrams](docs/architecture.md) |
| Find every guide and screenshot | [Documentation index](docs/README.md) |

## Produce your first draft

Install [Python 3.10+](https://www.python.org/downloads/) and [uv](https://docs.astral.sh/uv/getting-started/installation/).
Open a terminal in this source checkout:

```sh
uv sync --locked
uv run banking-agent list --implemented
uv run banking-agent demo 032 --mode deterministic --output runs/my-first-memo
```

Open `runs/my-first-memo/credit-memo.docx`. The Northbridge fictional borrower yields
**GBP 45m net debt**, **2.50x net leverage**, **5.00x interest coverage** and **0.50x headroom**
under its supplied fictional definition. Review `evidence.json`, `result.json` and `run.json`
beside the memo. [View the checked-in Word example](examples/outputs/032/credit-memo.docx).

This fixture requests PDF too. With no converter configured, its status is correctly `partial`:
the editable DOCX is available and the PDF is explicitly unavailable. Use a fresh output path
when repeating a run; previous work is preserved. No `.env` or Microsoft account is required.

## Browse without running a model

For a ready-made preview, extract the
[current catalogue ZIP](exports/0.3.0/banking-agent-kit-catalogue-0.3.0.zip) and open its `index.html`.
The [0.3.0 engineering preview notes](docs/release-notes-0.3.0.md) describe the verified scope.
The original 0.1.0 assets remain preserved. To build the current catalogue:

```sh
uv run banking-agent build-site --output dist/catalogue
```

Open `dist/catalogue/index.html`; search by task and filter department, input/output format,
maturity and exercised local host. Each implemented page links its actual editable examples.
See the [current screenshot walkthrough](docs/screenshots/README.md).

## Treasury, trading and your branding

Each preview below links a real editable synthetic output. Document images are **labelled HTML
views parsed from native files**, rather than Excel or PowerPoint screenshots. Source hashes,
capture tools and reproducible commands are in the [screenshot gallery](docs/screenshots/README.md).

![Actual trading catalogue showing four implemented tasks](docs/screenshots/trading-catalogue.png)

[Trading tasks and commands](docs/guides/treasury-trading.md); build with the catalogue command above.

![HTML preview of the generated liquidity workbook, showing cash and buffer calculations](docs/screenshots/liquidity-preview.png)

[Editable liquidity XLSX](examples/outputs/081/draft.xlsx):
`uv run banking-agent demo 081 --mode deterministic --output runs/liquidity`.
Available opening 100 + inflow 30 − outflow 50 = projected 80; restricted cash remains separate.

![HTML preview of the generated desk P&L bridge](docs/screenshots/pnl-preview.png)

[Editable P&L XLSX](examples/outputs/101/draft.xlsx):
`uv run banking-agent demo 101 --mode deterministic --output runs/pnl`.
Reported 125 minus explained 120 leaves residual 5 against supplied tolerance 2.

![HTML preview of an editable treasury committee slide with table and native chart data](docs/screenshots/committee-preview.png)

[Editable committee PPTX](examples/outputs/090/draft.pptx):
`uv run banking-agent demo 090 --mode deterministic --output runs/committee`.

![The same liquidity data in a fictional Harbour Example branding profile, HTML preview](docs/screenshots/liquidity-fictional-preview.png)

[Editable branded XLSX](examples/branded/081-fictional/draft.xlsx):
`uv run banking-agent demo 081 --mode deterministic --brand branding/fictional.json --output runs/branded-liquidity`.
[Make this your organisation's kit](branding/README.md) or download [editable blank templates](templates/README.md).
Editing a native master does not change future runs; the documented Python renderers control generation.

## How a demonstration runs

```mermaid
flowchart LR
    A[Original synthetic input] --> B[Schema and source checks]
    B --> C[Bounded Python business function]
    C --> D[Editable draft]
    C --> E[Evidence and checks]
    D --> F[Accountable human reviewer]
    E --> F
```

The Python runner owns arithmetic and rendering. Runtime instructions live in each workflow's
`instruction.md`. `SKILL.md` is the host entrypoint; `AGENTS.md` guides code contributors.
Live mode fails clearly because no evaluated provider adapter is configured.

## Develop and verify

```sh
uv run banking-agent doctor
uv run ruff check .
uv run ruff format --check .
uv run pytest -q
uv run banking-agent validate
uv run python scripts/check_docs.py
```

`make check` also runs the dependency-free Node launcher tests (Node.js 20+ required).
See [contributing](CONTRIBUTING.md), [repository map](docs/guides/development.md),
[acceptance criteria](ACCEPTANCE_CRITERIA.md), [security](SECURITY.md) and [roadmap](PLAN.md).
The original design materials are preserved in [docs/design](docs/design/README.md).

Original implementation and templates use [Apache-2.0](LICENSE); [NOTICE](NOTICE) defines scope.
No default telemetry, client data, banking approval or institution endorsement is included.
