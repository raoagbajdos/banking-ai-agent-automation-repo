# Original synthetic definitions

Simple cash equities, positive execution/benchmark prices and multiplier one. Execution VWAP = sum(quantity*price)/sum(quantity); side sign +1 buy, -1 sell. Adverse bps = sign*(VWAP/benchmark-1)*10000. Monetary adverse difference = sign*(VWAP-benchmark)*executed quantity. Positive means worse. Fees are positive costs reported separately; all-in is adverse amount plus fees. Show fill rate only against a supplied positive order quantity. Aggregate within one currency using benchmark-notional weights. Benchmark timestamp must precede fills within supplied freshness. This is not market impact, full implementation shortfall or best-execution certification; unfilled opportunity cost excluded.

Source locators are JSON pointers into the supplied input file plus its SHA-256. Rates, prices, causes and policy thresholds are never fetched or invented. Review, live-model and host validation remain independent.
