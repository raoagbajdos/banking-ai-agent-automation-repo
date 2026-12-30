# Field dictionary — Credit memorandum drafting

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/borrower` | str | Supply/confirm value and supporting source; null means unavailable |
| `/borrower_type` | str | Supply/confirm value and supporting source; null means unavailable |
| `/period` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/revenue/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/revenue/source_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/ebitda/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/ebitda/source_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/ebit/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/ebit/source_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/interest_expense/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/interest_expense/source_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/total_debt/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/total_debt/source_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/unrestricted_cash/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/facts/unrestricted_cash/source_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definitions/net_debt` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definitions/net_leverage` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definitions/interest_coverage` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definitions/max_net_leverage` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definitions/source_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/definitions/source_text` | str | Supply/confirm value and supporting source; null means unavailable |
| `/requested_formats/<index>` | str | Supply/confirm value and supporting source; null means unavailable |
| `/known_missing_information/<index>` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `net_debt` | GBP | total_debt - unrestricted_cash |
| `net_leverage` | x | (total_debt - unrestricted_cash) / ebitda |
| `interest_coverage` | x | ebit / interest_expense |
| `ratio_headroom` | x | max_net_leverage - net_leverage |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
