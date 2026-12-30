# Screenshot walkthrough

[Documentation index](../README.md) · [Quickstart](../quickstart.md)

These are captures of this repository's actual local static catalogue and checked-in synthetic
Word example. They are not mockups of Copilot, Foundry, AWS or Teams and do not imply host verification.
Image source hashes and capture metadata are in [capture.json](capture.json).

## Browse the catalogue

![Catalogue on a desktop browser](catalogue-desktop.png)

The search and filter controls separate the ten deterministic demonstrations from 90
catalogue-only entries. Every workflow remains visible by its stable ID.

## Find a task

![Actual search for the credit memorandum workflow](catalogue-search.png)

Select the result to inspect its source input, real output files, requirements and limitations.

## Inspect output and evidence

![Credit workflow page with real downloadable artifacts and metrics](credit-workflow.png)

The page shows actual deterministic run outputs. The Word file is editable; the evidence
and run records are separate. The PDF limitation remains visible.

![First-page Quick Look capture of the actual synthetic credit memo](credit-memo.png)

This is a preview of the checked-in DOCX, not a generated PDF or full pagination acceptance.
Full Office layout and external workbook recalculation review remain pending.

## Mobile view

![Catalogue at a 390-pixel mobile viewport](catalogue-mobile.png)

## Reproduce the browser screenshots

Requires installed Google Chrome and the optional locked browser dependency group:

```sh
uv run banking-agent build-site --output dist/catalogue
uv run --group browser python scripts/check_browser.py --site dist/catalogue --screenshots docs/screenshots
```

Select a fresh build directory if it exists. On macOS, add `--office-preview` to regenerate
the Word first-page capture through Quick Look. Browser checks run before screenshot metadata
is written. These captures use only original synthetic local files and no tenant accounts.
