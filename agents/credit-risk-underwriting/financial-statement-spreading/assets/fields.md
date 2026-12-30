# Field dictionary — Financial statement spreading

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/period` | str | Supply/confirm value and supporting source; null means unavailable |
| `/source_entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/source_currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/source_unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/source_period` | str | Supply/confirm value and supporting source; null means unavailable |
| `/accounting_basis` | str | Supply/confirm value and supporting source; null means unavailable |
| `/mapping/total assets` | str | Supply/confirm value and supporting source; null means unavailable |
| `/mapping/total liabilities` | str | Supply/confirm value and supporting source; null means unavailable |
| `/mapping/shareholders equity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/mapping/sales` | str | Supply/confirm value and supporting source; null means unavailable |
| `/mapping/operating costs` | str | Supply/confirm value and supporting source; null means unavailable |
| `/lines/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/lines/<index>/account` | str | Supply/confirm value and supporting source; null means unavailable |
| `/lines/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/balance_tolerance` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `assets` | GBP | sum(reported accounts mapped to assets) |
| `liabilities` | GBP | sum(reported accounts mapped to liabilities) |
| `equity` | GBP | sum(reported accounts mapped to equity) |
| `revenue` | GBP | sum(reported accounts mapped to revenue) |
| `expenses` | GBP | sum(reported accounts mapped to expenses) |
| `balance_difference` | GBP | assets - liabilities - equity |
| `reported_profit` | GBP | revenue - expenses |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
