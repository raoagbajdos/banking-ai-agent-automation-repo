# Field dictionary — Execution benchmark comparison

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
| `/max_benchmark_age_seconds` | int | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/desk` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/instrument` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/multiplier` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/side` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/order_quantity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/benchmark_price` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/benchmark_definition` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/benchmark_at` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/fees` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/fee_currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/fills/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/fills/<index>/quantity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/fills/<index>/price` | str | Supply/confirm value and supporting source; null means unavailable |
| `/orders/<index>/fills/<index>/at` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `B1_execution_vwap` | GBP | sum(fill quantity * price) / executed quantity |
| `B1_adverse_bps` | bps | side_sign * (execution VWAP / benchmark - 1) * 10000 |
| `B1_adverse_amount` | GBP | side_sign * (execution VWAP - benchmark) * executed quantity |
| `B1_fill_rate` | % | executed / supplied order quantity * 100 |
| `S1_execution_vwap` | GBP | sum(fill quantity * price) / executed quantity |
| `S1_adverse_bps` | bps | side_sign * (execution VWAP / benchmark - 1) * 10000 |
| `S1_adverse_amount` | GBP | side_sign * (execution VWAP - benchmark) * executed quantity |
| `S1_fill_rate` | % | executed / supplied order quantity * 100 |
| `total_adverse_amount` | GBP | sum order adverse amounts |
| `total_fees` | GBP | sum positive execution fees |
| `all_in_adverse_cost` | GBP | adverse amount + separately identified fees |
| `benchmark_notional_weighted_bps` | bps | sum adverse amounts / sum(benchmark price * executed quantity) * 10000 |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
