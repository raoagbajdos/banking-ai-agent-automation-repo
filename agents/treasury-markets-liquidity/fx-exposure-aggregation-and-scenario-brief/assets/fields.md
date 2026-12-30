# Field dictionary — FX exposure aggregation and scenario brief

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
| `/model` | str | Supply/confirm value and supporting source; null means unavailable |
| `/quotation` | str | Supply/confirm value and supporting source; null means unavailable |
| `/aggregation_rule` | str | Supply/confirm value and supporting source; null means unavailable |
| `/permitted_scopes/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/permitted_scopes/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/permitted_scopes/<index>/bucket` | str | Supply/confirm value and supporting source; null means unavailable |
| `/exposures/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/exposures/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/exposures/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/exposures/<index>/bucket` | str | Supply/confirm value and supporting source; null means unavailable |
| `/exposures/<index>/instrument` | str | Supply/confirm value and supporting source; null means unavailable |
| `/exposures/<index>/amount` | str | Supply/confirm value and supporting source; null means unavailable |
| `/rates/<index>/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/rates/<index>/at` | str | Supply/confirm value and supporting source; null means unavailable |
| `/rates/<index>/reporting_per_unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/rates/<index>/source_ref` | str | Supply/confirm value and supporting source; null means unavailable |
| `/max_rate_age_seconds` | int | Supply/confirm value and supporting source; null means unavailable |
| `/scenarios/<index>/name` | str | Supply/confirm value and supporting source; null means unavailable |
| `/scenarios/<index>/rate_shock_fraction` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `group_1_gross_positive` | EUR | linear signed cash-flow exposure; reporting currency units per exposure unit |
| `group_1_gross_negative` | EUR | linear signed cash-flow exposure; reporting currency units per exposure unit |
| `group_1_net` | EUR | linear signed cash-flow exposure; reporting currency units per exposure unit |
| `group_1_base_translation` | GBP | linear signed cash-flow exposure; reporting currency units per exposure unit |
| `group_1_scenario_1_translation` | GBP | net exposure * supplied rate * (1 + supplied shock) |
| `group_1_scenario_1_change` | GBP | shocked translation - base translation |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
