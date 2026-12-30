# Use the workflows

[Documentation index](README.md) · [Workflow directory](../agents/README.md)

## 1. Choose preview or execution

**Preview only:** extract the [0.1.0 catalogue archive](../exports/0.1.0/banking-agent-kit-catalogue-0.1.0.zip)
and open `index.html`. Inspect real synthetic examples without Python, a key or a model.
It is a preserved release snapshot; current screenshots come from the current source build.

**Create a fresh draft:** use Python 3.10+ and uv in this source checkout. Initial dependency
installation may require internet access; the installed deterministic run needs no cloud service.

```sh
uv sync --locked
uv run banking-agent doctor
uv run banking-agent list --implemented
```

`doctor` reports dependencies and unverified integrations; it does not grant tenant permissions.
`list` without `--implemented` includes all 104 catalogue entries.

## 2. Run a credit memo

```sh
uv run banking-agent demo 032 --mode deterministic --output runs/credit-review-01
```

The workflow uses its bundled FY2026 Northbridge fixture and does not call a language model.
Expect a visibly synthetic draft and these computed values:

| Measure | Expected value |
| --- | --- |
| Net debt | GBP 45,000,000.00 |
| Net leverage | 2.50x |
| Interest coverage | 5.00x |
| Headroom against the supplied fictional maximum | 0.50x |

Passing this comparison does not establish overall covenant compliance or a lending decision.
Missing maturity, forecast, collateral, policy and outlook information stays visible.

## 3. Open the result and inspect evidence

| File in `runs/credit-review-01/` | Use it for |
| --- | --- |
| `credit-memo.docx` | Edit and review the draft in Word or another compatible editor |
| `result.json` | Inspect metrics, checks, limitations and artifact hashes |
| `evidence.json` | Resolve source IDs to supplied CSV rows and fictional terms |
| `run.json` | Inspect observable stages, versions, source hashes and failures |

The sample requests a PDF; without a configured converter, `partial` is expected and no PDF
is claimed. A failed renderer releases a failed run record. Other workflows use `draft.docx`,
`draft.xlsx`, `draft.pptx` or `draft.html` as applicable.

![Actual credit workflow page showing downloadable artifacts and computed metrics](screenshots/credit-workflow.png)

## 4. Try a different task

```sh
uv run banking-agent demo 001 --mode deterministic --output runs/reconciliation-01
uv run banking-agent demo 031 --mode deterministic --output runs/spread-01
uv run banking-agent demo 091 --mode deterministic --output runs/kyc-01
```

The [directory](../agents/README.md) lists all eighteen implemented IDs and output formats.
Choose a new output directory on each run; an existing path is rejected to preserve prior work.

## 5. Use your own synthetic fixture

Copy a package's entire `examples/` folder to a private working directory outside version control.
Edit `input.json` within its `input.schema.json` contract. For 032 also update the matching
`borrower-facts.csv` and `terms.json`; changing the input alone deliberately causes an evidence conflict.

```sh
uv run banking-agent demo 032 --mode deterministic --input /absolute/path/to/synthetic/input.json --output runs/custom-credit-01
```

Credit sources default to the input's folder; `--source-dir` can select their explicit local location.
On Windows use a real local path such as `--input "C:\work\synthetic\input.json"`; quote any
path containing spaces. The `/absolute/path/…` example is a placeholder, not a bundled file.
Do not put real client documents into these public synthetic demonstrations. Connected,
permission-controlled deployments require the work in the [extension guide](guides/extending.md).

## Troubleshooting

| Symptom | Action |
| --- | --- |
| uv not found | Follow the [uv installer](https://docs.astral.sh/uv/getting-started/installation/) |
| Checkout/catalogue not found | Run in the checkout root, or put `--root /path/to/checkout` before the command |
| Output directory already exists | Select a new `--output` path |
| Catalogue-only workflow | Select one of the eighteen implemented IDs |
| Conflicting financial evidence | Reconcile input, CSV, entity, period, currency and supplied terms |
| Live mode unavailable | This release has no model adapter; use explicit deterministic mode |
| Empty or stale procedure result | Supply one current, permitted, approved synthetic procedure |

The proposed ten-minute first-use target has not been measured with a non-engineer.
