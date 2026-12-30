# 0.3.0 engineering preview: treasury, trading and editable documents

Choose from 18 deterministic synthetic workflows and produce editable documents locally without
cloud keys. This batch implements treasury 081/082/085/090 and trading 101–104. It adds native
blank masters and field dictionaries for all implemented workflows, one validated local JSON
branding contract and actual screenshots with source hashes.

The additive catalogue migration preserves the ordered original 001–100 identities and priorities.
Measured coverage is 104 catalogue entries across 11 departments, 18 deterministic demos and
86 remaining specifications. These are not evaluated live-model agents or production approvals.

[Exact commands, input contracts and outputs for all eight tasks](guides/treasury-trading.md) ·
[Native template gallery](../templates/README.md) · [Branding](../branding/README.md) ·
[Screenshot gallery and reproduction commands](screenshots/README.md)

Independent expectations include liquidity 100 +30 −50 =80, FX 850 →935 under a supplied +10%
shock, desk P&L residual 5 versus tolerance 2, and buy/sell execution costs of +100 bps/+100 each.
Domain-specific difficult tests cover missing/stale values, scope, duplicates, lifecycle changes,
partial fills, tolerances and unsupported instruments. Partial results include source-linked
warnings in the separate checks register.

Verified locally: `make check` (232 Python / 4 Node tests, Ruff, links, 39 generated schemas,
104 catalogue identities and 18 packages), 18 independent own-fixture evaluations, 22 isolated
ZIP/branding runs, actual private offline npx execution and browser checks. Distribution build
and clean-wheel evidence are recorded in [STATUS](../STATUS.md) and `evals/packaging-results.json`.
Twenty versioned ZIPs (source, catalogue and 18 skills) passed checksum/integrity/path checks.
Clean extracted source produced independent treasury/trading outputs offline without importing
the original checkout; see `evals/release-results-0.3.0.json`.
The standalone tests have no monorepo, Pydantic or jsonschema available; both new departments
exercise default, bundled custom and explicit custom-brand override routes.

Native masters are manual editable starting points. Future generated output uses Python and
Markdown definitions. XLSX fixture caches are checked, but external Office recalculation is
unverified. Four document screenshots are explicitly labelled HTML approximations parsed from
actual native files; the Word first page is macOS Quick Look. Full native Office layout, human
domain review, a PDF converter and non-engineer first-use observation remain pending.

Copilot, Foundry, Bedrock AgentCore, Teams and MCP guides remain extension routes without new
host validation. No provider/model was evaluated, no npm package was published and no cloud
infrastructure was provisioned. The remaining 86 workflows retain their own implementation gates.

PR-ready description: implement eight treasury/trading workflows with strict inputs, Decimal
calculations and source-linked editable drafts; preserve the original catalogue through an
additive migration; add reusable native templates, offline branding and portable exports; refresh
actual examples, screenshots and status evidence while retaining explicit review/host limits.
