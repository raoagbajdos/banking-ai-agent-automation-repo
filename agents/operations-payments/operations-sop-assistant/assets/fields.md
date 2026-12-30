# Field dictionary — Operations SOP assistant

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/question` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/id` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/title` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/version` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/effective` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/expires` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/approved` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/roles/<index>` | str | Supply/confirm value and supporting source; null means unavailable |
| `/procedures/<index>/steps/<index>` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `matching_permitted_procedures` | count | approved, in-scope, effective title-keyword matches |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
