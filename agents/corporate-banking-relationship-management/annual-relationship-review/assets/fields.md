# Field dictionary — Annual relationship review

Native masters are editable manual working documents. Future runner outputs are generated from the Python/Markdown definitions; editing this master does not customise subsequent runs.

## User-supplied input fields

| JSON pointer (first list item represents every item) | Type | Responsibility |
| --- | --- | --- |
| `/synthetic` | bool | Supply/confirm value and supporting source; null means unavailable |
| `/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/as_of` | str | Supply/confirm value and supporting source; null means unavailable |
| `/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prior/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prior/period` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prior/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prior/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prior/revenue` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prior/approved_exposure` | str | Supply/confirm value and supporting source; null means unavailable |
| `/prior/service_incidents` | int | Supply/confirm value and supporting source; null means unavailable |
| `/current/entity` | str | Supply/confirm value and supporting source; null means unavailable |
| `/current/period` | str | Supply/confirm value and supporting source; null means unavailable |
| `/current/currency` | str | Supply/confirm value and supporting source; null means unavailable |
| `/current/unit` | str | Supply/confirm value and supporting source; null means unavailable |
| `/current/revenue` | str | Supply/confirm value and supporting source; null means unavailable |
| `/current/approved_exposure` | str | Supply/confirm value and supporting source; null means unavailable |
| `/current/service_incidents` | int | Supply/confirm value and supporting source; null means unavailable |
| `/objectives/<index>` | str | Supply/confirm value and supporting source; null means unavailable |

## Calculated fields

| Result | Units | Definition |
| --- | --- | --- |
| `revenue_change` | GBP | current.revenue - prior.revenue |
| `revenue_growth_percent` | % | (current.revenue - prior.revenue) / prior.revenue * 100 |
| `exposure_change` | GBP | current.approved_exposure - prior.approved_exposure |
| `incident_change` | count | current.service_incidents - prior.service_incidents |

## Optional and reviewer fields

Optional values are those allowed as null or documented defaults by input.schema.json, never substituted with zero. Prepared-by, reviewer, report date, desk/entity and reference number are per-run data; no approval is inferred. Workbook formula caches match the original fixture; Excel/LibreOffice recalculation has not been exercised. Recalculate after editing and inspect checks/source links.

## Branding

Masters use **Your organisation** and an original **Your logo** placeholder. Select an approved local JSON profile with `--brand` when generating outputs. Keep SYNTHETIC / DRAFT labels and project attribution.
