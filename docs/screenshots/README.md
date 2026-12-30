# Screenshot walkthrough

[Documentation index](../README.md) · [Treasury and trading commands](../guides/treasury-trading.md)

These are real captures of local synthetic files. No cloud, Copilot or Teams interface is
pictured. [capture.json](capture.json) records source/image hashes, tools, versions, viewport
and (for content previews) the native file and slide number. HTML previews are approximations
parsed from actual Office files; they do not establish native pagination or Office recalculation.

## Treasury and trading catalogue

![Actual treasury catalogue filtered to four implemented tasks](treasury-catalogue.png)

![Actual trading catalogue filtered to four implemented tasks](trading-catalogue.png)

Build with `uv run banking-agent build-site --output dist/catalogue`. Open `index.html`, select
a department and deterministic-demo maturity. The current catalogue contains 104 entries,
18 demonstrations and 86 specifications. Original IDs and priorities are preserved.

## Liquidity and branding

![HTML preview of actual generated liquidity workbook with default branding](liquidity-preview.png)

[Editable XLSX](../../examples/outputs/081/draft.xlsx) · [Blank master and fields](../../templates/README.md)

```sh
uv run banking-agent demo 081 --mode deterministic --output runs/liquidity
```

![HTML preview of the same liquidity workbook with fictional Harbour Example branding](liquidity-fictional-preview.png)

[Editable branded XLSX](../../examples/branded/081-fictional/draft.xlsx) · [Branding guide](../../branding/README.md)

```sh
uv run banking-agent demo 081 --mode deterministic --brand branding/fictional.json --output runs/branded-liquidity
```

Both views show the actual workbook's cached synthetic values: 100 opening available cash +30
inflow −50 outflow =80 projected. Profile selection does not alter calculations or review state.

## Trading bridge and committee slide

![HTML preview of actual desk P&L bridge with reported, explained and residual values](pnl-preview.png)

[Editable P&L XLSX](../../examples/outputs/101/draft.xlsx):
`uv run banking-agent demo 101 --mode deterministic --output runs/pnl`.
Reported 125, components 120, residual 5, supplied tolerance 2. Review exceptions in the DOCX too.

![HTML preview of a treasury committee slide including editable table and chart data](committee-preview.png)

[Editable PPTX](../../examples/outputs/090/draft.pptx):
`uv run banking-agent demo 090 --mode deterministic --output runs/committee`.
The slide number is recorded in capture metadata. Its chart values come from the actual PPTX;
this HTML layout does not claim to reproduce PowerPoint's font metrics or slide rendering.

## Full catalogue and credit example

![Actual catalogue on a desktop browser](catalogue-desktop.png)

![Actual search for the credit memorandum task](catalogue-search.png)

![Credit workflow page with actual downloadable artifacts and metrics](credit-workflow.png)

![First-page native Quick Look capture of the actual synthetic credit memo](credit-memo.png)

[Editable credit DOCX](../../examples/outputs/032/credit-memo.docx):
`uv run banking-agent demo 032 --mode deterministic --output runs/credit`.
The Word image is a macOS Quick Look first-page capture, not a PDF or full pagination review.

![Actual catalogue at a 390-pixel mobile viewport](catalogue-mobile.png)

## Reproduce captures

Requires installed Google Chrome and the optional locked browser dependency group:

```sh
uv run python scripts/build_templates.py
uv run python scripts/refresh_examples.py
uv run banking-agent build-site --output dist/catalogue
uv run --group browser python scripts/check_browser.py --site dist/catalogue --screenshots docs/screenshots --office-preview
```

Use a fresh site directory if the path already exists. On other platforms omit `--office-preview`
and retain the clearly labelled existing Word capture. Native files are reopened with pinned
Office parsers before HTML previews are built; browser checks verify source hashes and mobile
fit before writing capture metadata. Full Office layout and external workbook recalculation
remain pending. Refresh affected examples and screenshots together when a renderer changes.
