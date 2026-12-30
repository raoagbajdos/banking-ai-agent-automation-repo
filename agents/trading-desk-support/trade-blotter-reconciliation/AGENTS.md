# Engineering guidance: 102

Inherit root rules. Preserve catalogue identity, priority and source lineage.

Normalise both exports to the explicit identity field mapping. Stable trade IDs select highest integer revision; a cancelled highest revision removes the active trade. Gaps are allowed in snapshot revisions; duplicate revisions remain unresolved and no winner is selected. Selected revisions and all fields must agree within explicit quantity/price tolerances; dates and text match exactly. Missing quantity/price is not zero or a match. No fuzzy matching, booking or settlement.

Meaningful checks: stable-key match and unmatched IDs; price/quantity tolerance boundaries; amendment selects highest revision; cancelled highest revision; duplicate and missing-versus-zero. Keep independent oracles. Regenerate examples, native templates and featured screenshots after renderer/business changes.
