# Field dictionary — Reconciliation break triage

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/account` | str | Supply/confirm value and supporting source; null means unavailable |
| `/sign_convention` | str | Supply/confirm value and supporting source; null means unavailable |
| `/tolerance` | str | Supply/confirm value and supporting source; null means unavailable |
| `/max_days` | int | Supply/confirm value and supporting source; null means unavailable |
| `/bank/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/bank/<index>/reference` | str | Supply/confirm value and supporting source; null means unavailable |
| `/bank/<index>/account` | str | Supply/confirm value and supporting source; null means unavailable |
| `/bank/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/bank/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/bank/<index>/date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/ledger/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/ledger/<index>/reference` | str | Supply/confirm value and supporting source; null means unavailable |
| `/ledger/<index>/account` | str | Supply/confirm value and supporting source; null means unavailable |
| `/ledger/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/ledger/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/ledger/<index>/date` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `proposed_matches` | count | unique mutually unambiguous candidates |
| `signed_balance_difference` | GBP | sum(bank.amount) - sum(ledger.amount) |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
