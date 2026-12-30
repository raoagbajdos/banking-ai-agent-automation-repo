# Field dictionary — Trade-blotter reconciliation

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
| `/lifecycle_rule` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/instrument` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/price` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/quantity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/revision` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/settlement_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/side` | str | Supply/confirm value and supporting source; null means unavailable |
| `/field_mapping/trade_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/quantity_tolerance` | str | Supply/confirm value and supporting source; null means unavailable |
| `/price_tolerance` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/record_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/trade_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/revision` | int | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/state` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/desk` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/instrument` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/side` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/quantity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/price` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/trade_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/left/<index>/settlement_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/record_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/trade_id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/revision` | int | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/state` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/desk` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/instrument` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/side` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/quantity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/price` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/trade_date` | str | Supply/confirm value and supporting source; null means unavailable |
| `/right/<index>/settlement_date` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `exact_matches` | count | explicit stable trade IDs; highest-revision lifecycle rule |
| `field_mismatches` | count | explicit stable trade IDs; highest-revision lifecycle rule |
| `unmatched_records` | count | explicit stable trade IDs; highest-revision lifecycle rule |
| `cancelled_both` | count | explicit stable trade IDs; highest-revision lifecycle rule |
| `unresolved_duplicates` | count | explicit stable trade IDs; highest-revision lifecycle rule |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
