# Engineering guidance: 081

Inherit root rules. Preserve catalogue identity, priority and source lineage.

Account-only as-of model: confirmed total less restricted cash equals opening available cash. Include only later flows through cutoff that are not explicitly included in the balance. Restricted cash and undrawn facilities are separate and never added to projected available cash. Missing/stale balances are unavailable, not zero. Each account retains its entity and currency; cross-account/FX aggregation is unsupported. Compare only supplied buffers.

Meaningful checks: 100 + 30 - 50 = 80; restricted 30 separate; already-included flow exclusion; missing/stale/future balance; unmapped account and duplicates; cutoff and buffer boundary. Keep independent oracles. Regenerate examples, native templates and featured screenshots after renderer/business changes.
