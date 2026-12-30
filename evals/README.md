# Evaluation evidence

`offline-results.json` records observed normal-fixture metrics, independent oracles,
code/fixture hashes, formats and local durations. Reproduce with `uv run python scripts/evaluate.py`.
These are deterministic demonstrations; provider/model are none and model cost is unmeasured/null.

`standalone-results.json` records the clean-directory ZIP runs with documented Office libraries
and without the monorepo, Pydantic or jsonschema. Reproduce with `uv run python scripts/smoke_exports.py`.

`browser-results.json` records actual local browser observations; `artifact-review.json`
distinguishes structural, thumbnail and visual limitations, including the failed PPTX render attempt.

Domain-specific difficult cases live in tests/test_credit.py, tests/test_p0.py and tests/test_treasury_trading.py and each
package's evals directory. Portable-validator correctness and distribution checks live in
tests/test_distribution.py. No live model, host installation or banking-expert acceptance is implied.

The 0.2.0 maintenance checks additionally record actual private-tarball execution in
`npx-results.json` and clean non-editable wheel execution in `packaging-results.json`.
Screenshot provenance is under `docs/screenshots/capture.json`. These local developer routes
do not establish a Copilot, Teams, Foundry or AWS integration.

Applicability:

| Task | Material domain checks | Inapplicable or unsupported categories |
| --- | --- | --- |
| Reconciliation | Signed amounts, unique matches, currency/account, date window, duplicates | No ratio denominator, policy text or external posting |
| SOP | Permitted/current/approved sources, ambiguous versions, inert malicious prose | No financial arithmetic; local role filter is not authenticated enterprise retrieval |
| LC | Amount/currency, shipment/expiry/interval, required docs, amendments | No distributed ICC rules or legal compliance conclusions |
| Meeting | Entity, action owners/status/dates, objectives, duplicates | No research/model extraction or financial-ratio calculations |
| Annual relationship | Consecutive periods, entity/currency/units, zero revenue base, signed changes | No borrower credit metrics or policy thresholds |
| Portfolio | Same-currency aggregation, renewal window, action entity, duplicates | No FX conversion or connected portfolio entitlements |
| Spread | Account mapping, statement scope, balance identity, signs, formulas | No OCR, adjustments or bank/insurance-specific spread |
| Credit memo | Independent metrics, source conflicts, scope, definitions, denominator, rounding | No actual policy/rating model; fictional FY term is not a regulatory policy |
| Covenant | Supplied cap/adjustments/definition/test date, certificate tolerance, denominator | No free-form agreement interpretation, waivers or communications |
| KYC | Entity, current policy, required fields/types, expiry, duplicate versions | No authenticity verification, risk classification or clearance |

Shared failure checks cover missing fields, output-generation failure and a simulated renderer
timeout; failure releases only an observable failed record. There are no external action tools,
so effect-approval/replay tests are inapplicable until a separately authorised backend exists.
Human narrative quality and full artifact visual review remain pending, not automatically passed.

The 0.3.0 suite adds eight independent treasury/trading oracles and domain-specific failure cases.
`tests/test_branding_templates.py` checks all 18 implementations under both profiles and reopens
blank masters. Standalone checks include bundled and explicit custom-brand overrides for 081/101.
The latest screenshot provenance distinguishes native Word Quick Look from HTML previews parsed
from actual XLSX/PPTX contents; it does not replace full Office/recalculation review.
