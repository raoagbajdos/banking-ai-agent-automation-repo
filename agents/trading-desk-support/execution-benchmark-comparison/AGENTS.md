# Engineering guidance: 103

Inherit root rules. Preserve catalogue identity, priority and source lineage.

Simple cash equities, positive execution/benchmark prices and multiplier one. Execution VWAP = sum(quantity*price)/sum(quantity); side sign +1 buy, -1 sell. Adverse bps = sign*(VWAP/benchmark-1)*10000. Monetary adverse difference = sign*(VWAP-benchmark)*executed quantity. Positive means worse. Fees are positive costs reported separately; all-in is adverse amount plus fees. Show fill rate only against a supplied positive order quantity. Aggregate within one currency using benchmark-notional weights. Benchmark timestamp must precede fills within supplied freshness. This is not market impact, full implementation shortfall or best-execution certification; unfilled opportunity cost excluded.

Meaningful checks: buy100@101 vs100 gives100bps/100cost; sell100@99 vs100 same adverse100; partial fills and weighted VWAP; freshness/zero benchmark; unsupported convention/mixed currency; notional-weighted aggregation and fees. Keep independent oracles. Regenerate examples, native templates and featured screenshots after renderer/business changes.
