# Engineering guidance: 085

Inherit root rules. Preserve catalogue identity, priority and source lineage.

Linear cash-flow translation only. Rate is reporting-currency units per unit of exposure currency. Show gross positive and gross negative signed exposure before netting, and net only within explicitly permitted entity/currency/bucket groups. Apply only supplied fractional rate shocks. Preserve unrounded arithmetic and display money to two places. Derivative notionals, stale rates, unsupported scopes/instruments and non-positive shocked rates are rejected. Scenario translation is not a forecast or hedge recommendation.

Meaningful checks: EUR 1000 * GBP .85/EUR = 850; shock .10 -> 935, change85; gross positive/negative before net; stale/missing rate; derivative notional rejection; scope and scenario bounds. Keep independent oracles. Regenerate examples, native templates and featured screenshots after renderer/business changes.
