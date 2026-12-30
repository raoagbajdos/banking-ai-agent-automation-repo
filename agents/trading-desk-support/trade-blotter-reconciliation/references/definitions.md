# Original synthetic definitions

Normalise both exports to the explicit identity field mapping. Stable trade IDs select highest integer revision; a cancelled highest revision removes the active trade. Gaps are allowed in snapshot revisions; duplicate revisions remain unresolved and no winner is selected. Selected revisions and all fields must agree within explicit quantity/price tolerances; dates and text match exactly. Missing quantity/price is not zero or a match. No fuzzy matching, booking or settlement.

Source locators are JSON pointers into the supplied input file plus its SHA-256. Rates, prices, causes and policy thresholds are never fetched or invented. Review, live-model and host validation remain independent.
