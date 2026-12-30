# Field dictionary — Daily desk P&L reconciliation and commentary

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/reported_at` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prepared_by` | str | Supply/confirm value and supporting source; null means unavailable |
| `/reviewer` | str | Supply/confirm value and supporting source; null means unavailable |
| `/reference_number` | str | Supply/confirm value and supporting source; null means unavailable |
| `/desk` | str | Supply/confirm value and supporting source; null means unavailable |
| `/valuation_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/sign_definition` | str | Supply/confirm value and supporting source; null means unavailable |
| `/reported_pnl` | str | Supply/confirm value and supporting source; null means unavailable |
| `/reported_source_ref` | str | Supply/confirm value and supporting source; null means unavailable |
| `/residual_tolerance` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/category` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/desk` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/valuation_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/note` | str | Supply/confirm value and supporting source; null means unavailable |
| `/components/<index>/source_ref` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `reported_pnl` | GBP | supplied reported desk P&L |
| `component_sum` | GBP | sum signed approved components |
| `fees` | GBP | sum components with category fees; signed P&L convention |
| `unexplained_residual` | GBP | reported P&L - component sum |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
