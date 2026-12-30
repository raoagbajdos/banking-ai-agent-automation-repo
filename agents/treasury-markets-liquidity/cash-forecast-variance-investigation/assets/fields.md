# Field dictionary — Cash forecast variance investigation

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
| `/forecast_version` | str | Supply/confirm value and supporting source; null means unavailable |
| `/period_start` | str | Supply/confirm value and supporting source; null means unavailable |
| `/period_end` | str | Supply/confirm value and supporting source; null means unavailable |
| `/complete_through` | str | Supply/confirm value and supporting source; null means unavailable |
| `/forecast/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/forecast/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/forecast/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/forecast/<index>/date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/forecast/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/forecast/<index>/owner` | str | Supply/confirm value and supporting source; null means unavailable |
| `/forecast/<index>/source_ref` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actual/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actual/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actual/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actual/<index>/date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actual/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actual/<index>/owner` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actual/<index>/source_ref` | str | Supply/confirm value and supporting source; null means unavailable |
| `/approved_mapping/<index>/forecast_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/approved_mapping/<index>/actual_id` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `period_forecast` | GBP | sum signed full-period forecast |
| `reported_actual` | GBP | sum signed actual through complete_through |
| `period_variance` | GBP | actual - forecast; unavailable until full period is complete |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
