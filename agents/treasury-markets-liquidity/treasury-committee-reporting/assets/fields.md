# Field dictionary — Treasury committee reporting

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
| `/period` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/section` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/period` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/value` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/definition` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/source_run` | str | Supply/confirm value and supporting source; null means unavailable |
| `/snapshots/<index>/source_ref` | str | Supply/confirm value and supporting source; null means unavailable |
| `/decisions_for_review/<index>` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actions/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actions/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actions/<index>/task` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actions/<index>/owner` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actions/<index>/due` | str | Supply/confirm value and supporting source; null means unavailable |
| `/actions/<index>/status` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `snapshot_L1` | GBP | Supplied synthetic liquidity amount; no cross-metric aggregation |
| `snapshot_F1` | GBP | Supplied synthetic funding amount; no cross-metric aggregation |
| `snapshot_R1` | GBP | Supplied synthetic risk amount; no cross-metric aggregation |
| `snapshot_S1` | GBP | Supplied synthetic scenario amount; no cross-metric aggregation |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
