# Original synthetic definitions

Linear cash-flow translation only. Rate is reporting-currency units per unit of exposure currency. Show gross positive and gross negative signed exposure before netting, and net only within explicitly permitted entity/currency/bucket groups. Apply only supplied fractional rate shocks. Preserve unrounded arithmetic and display money to two places. Derivative notionals, stale rates, unsupported scopes/instruments and non-positive shocked rates are rejected. Scenario translation is not a forecast or hedge recommendation.

Source locators are JSON pointers into the supplied input file plus its SHA-256. Rates, prices, causes and policy thresholds are never fetched or invented. Review, live-model and host validation remain independent.
