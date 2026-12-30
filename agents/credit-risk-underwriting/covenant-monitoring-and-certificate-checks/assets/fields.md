# Field dictionary — Covenant monitoring and certificate checks

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definition/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definition/effective` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definition/test_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definition/formula` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definition/max_ratio` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definition/cash_cap` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definition/permitted_adjustments/<index>` | str | Supply/confirm value and supporting source; null means unavailable |
| `/financial_test_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/drawn_debt` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unrestricted_cash` | str | Supply/confirm value and supporting source; null means unavailable |
| `/reported_ebitda` | str | Supply/confirm value and supporting source; null means unavailable |
| `/adjustments/<index>/name` | str | Supply/confirm value and supporting source; null means unavailable |
| `/adjustments/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/certificate_ratio` | str | Supply/confirm value and supporting source; null means unavailable |
| `/certificate_tolerance` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `permitted_cash` | GBP | min(unrestricted_cash, definition.cash_cap) |
| `covenant_ebitda` | GBP | reported_ebitda + permitted adjustments |
| `covenant_net_leverage` | x | (drawn_debt - permitted_cash) / covenant_ebitda |
| `covenant_headroom` | x | definition.max_ratio - covenant_net_leverage |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
