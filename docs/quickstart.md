# First synthetic output

For a business preview, open the generated catalogue's `index.html` and select a deterministic
demo. Download its real example output and evidence. No key, cloud account, terminal or environment
file is required for browsing. The site is currently a local build, not a published URL.

To regenerate the catalogue from this checkout, an engineer runs:

```sh
uv sync --locked
uv run banking-agent build-site --output dist/site
```

For a fresh local document, the engineer runs:

```sh
uv run banking-agent demo 032 --mode deterministic --output runs/my-first-memo
```

Open `credit-memo.docx`, then `result.json`, `evidence.json` and `run.json`.
The fictional FY2026 industrial borrower has GBP 45m net debt, 2.50x net leverage,
5.00x interest coverage and 0.50x headroom under its supplied example term.
Missing cash-flow forecasts, maturity profile, security, policy and outlook remain explicit.
The PDF request is partial because no converter is configured. A draft is not a lending decision.

Replace `032` with another implemented P0 ID: 001, 008, 012, 021, 022, 027, 031, 033 or 091.
Choose a fresh output directory each time. For a custom synthetic input use `--input` and, for
credit, the matching source CSV and terms beside that file or in an explicit `--source-dir`.
Other catalogue IDs are specifications and fail clearly if requested for execution.

The proposed ten-minute target has not been observed with a non-engineer. Local automated
run durations are not a substitute for that usability test.
