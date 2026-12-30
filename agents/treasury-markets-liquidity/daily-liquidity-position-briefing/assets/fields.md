# Field dictionary — Daily liquidity position briefing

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
| `/aggregation_rule` | str | Supply/confirm value and supporting source; null means unavailable |
| `/cutoff` | str | Supply/confirm value and supporting source; null means unavailable |
| `/max_balance_age_seconds` | int | Supply/confirm value and supporting source; null means unavailable |
| `/accounts/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/accounts/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/accounts/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/accounts/<index>/buffer` | str | Supply/confirm value and supporting source; null means unavailable |
| `/accounts/<index>/undrawn_facility` | str | Supply/confirm value and supporting source; null means unavailable |
| `/balances/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/balances/<index>/account_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/balances/<index>/at` | str | Supply/confirm value and supporting source; null means unavailable |
| `/balances/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/balances/<index>/restricted` | str | Supply/confirm value and supporting source; null means unavailable |
| `/flows/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/flows/<index>/account_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/flows/<index>/at` | str | Supply/confirm value and supporting source; null means unavailable |
| `/flows/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/flows/<index>/included_in_balance` | bool | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `A1_opening_available` | GBP | opening_available |
| `A1_restricted_cash` | GBP | restricted_cash |
| `A1_inflows` | GBP | inflows |
| `A1_outflows` | GBP | outflows |
| `A1_projected_cash` | GBP | opening available + subsequent inflows - subsequent outflows; restricted and undrawn facilities excluded |
| `A1_buffer_headroom` | GBP | buffer_headroom |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
