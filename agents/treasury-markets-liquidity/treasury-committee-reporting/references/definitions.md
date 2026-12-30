# Original synthetic definitions

A complete standalone supplied-snapshot contract: each value carries entity, currency, units, period, date, definition, source_run and source_ref. Source_run is a supplied synthetic identifier, not a claim that a prior agent executed. Require compatible dates/periods/currencies and preserve each definition; do not add heterogeneous metrics. Missing sections remain unavailable. Decisions and actions require named reviewers/owners; no effects occur.

Source locators are JSON pointers into the supplied input file plus its SHA-256. Rates, prices, causes and policy thresholds are never fetched or invented. Review, live-model and host validation remain independent.
