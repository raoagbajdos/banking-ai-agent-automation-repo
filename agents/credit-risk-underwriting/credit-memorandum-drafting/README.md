# Credit memorandum drafting

Prepare a draft credit memo for an industrial corporate borrower using six verified financial facts and supplied fictional definitions. The accountable credit officer reviews the result; this tool makes no lending decision.

## Try the example

From the checkout root: `uv run banking-agent demo 032 --mode deterministic`.
Open `runs/credit-demo/credit-memo.docx`, `result.json` and `evidence.json`.
The fixture is Northbridge Components Ltd (fictional), FY2026, GBP ones.
Expected net debt is GBP 45,000,000; net leverage 2.50x; interest coverage 5.00x; ratio headroom 0.50x.
The supplied fixture requests a PDF; without a converter this is correctly a partial draft with DOCX available.

## Requirements and limitations

Python 3.10+ and locked dependencies; no key or cloud. Only the explicit industrial-corporate definition set is supported. No ratings, collateral valuation, lending approval, policy advice or real-company data. Domain review pending. No host installation verified. The difficult fixture intentionally conflicts with the source CSV; use it to check rejection rather than silently changing financials.

## Starter request

“Prepare a source-linked draft credit memo from these verified industrial-company facts and the supplied covenant definitions. List missing information and leave the decision to my credit officer.”

## Installation and extension

Local route above is available. Personal skill export is a separate target and is not a verified Copilot installation. Runtime business rules are in `instruction.md`; calculation implementation is in `src/banking_agents/credit.py` in the checkout. See `references/definitions.md`.

## Other routes and development

[Run and inspect outputs](../../../docs/quickstart.md) · [Extend this workflow](../../../docs/guides/extending.md) · [Copilot](../../../docs/copilot.md) · [Foundry](../../../docs/guides/foundry.md) · [AWS](../../../docs/guides/aws.md) · [Teams sharing](../../../docs/guides/teams.md) · [Local npx launcher](../../../packages/cli/README.md).

Cloud and tenant routes are documented integration paths; this package has no verified host installation.
