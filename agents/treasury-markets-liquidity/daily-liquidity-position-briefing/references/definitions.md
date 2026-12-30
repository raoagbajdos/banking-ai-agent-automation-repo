# Original synthetic definitions

Account-only as-of model: confirmed total less restricted cash equals opening available cash. Include only later flows through cutoff that are not explicitly included in the balance. Restricted cash and undrawn facilities are separate and never added to projected available cash. Missing/stale balances are unavailable, not zero. Each account retains its entity and currency; cross-account/FX aggregation is unsupported. Compare only supplied buffers.

Source locators are JSON pointers into the supplied input file plus its SHA-256. Rates, prices, causes and policy thresholds are never fetched or invented. Review, live-model and host validation remain independent.
