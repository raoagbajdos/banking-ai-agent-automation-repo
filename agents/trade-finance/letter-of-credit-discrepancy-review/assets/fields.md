# Field dictionary — Letter of credit discrepancy review

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/rule_set` | str | Supply/confirm value and supporting source; null means unavailable |
| `/terms/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/terms/beneficiary` | str | Supply/confirm value and supporting source; null means unavailable |
| `/terms/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/terms/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/terms/latest_shipment` | str | Supply/confirm value and supporting source; null means unavailable |
| `/terms/expiry` | str | Supply/confirm value and supporting source; null means unavailable |
| `/terms/max_presentation_days` | int | Supply/confirm value and supporting source; null means unavailable |
| `/terms/required_documents/<index>` | str | Supply/confirm value and supporting source; null means unavailable |
| `/presentation/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/presentation/beneficiary` | str | Supply/confirm value and supporting source; null means unavailable |
| `/presentation/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/presentation/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/presentation/shipment_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/presentation/presentation_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/presentation/documents/<index>` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `potential_discrepancies` | count | failed explicit fictional term checks |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
