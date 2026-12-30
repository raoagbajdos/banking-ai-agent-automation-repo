# Additive catalogue contract — schema 2.0

The active [catalogue](catalogue.json) has an explicit `schema_version: "2.0"`. It preserves
the original 001–100 entries as an ordered immutable identity core and permits additive entries.
Original source material and the 0.1.0 release remain unchanged.

## Migration from the fixed-size design

1. Add the schema-version field and validate against [catalogue.schema.json](../schemas/catalogue.schema.json).
2. Keep every core ID, slug, name, priority and department identical and in the original order.
   The validator compares this prefix with the [original baseline](../docs/design/build-pack/catalogue.json).
3. Append unique IDs above the maximum core ID, with unique slugs. Do not renumber old entries.
4. Declare each department exactly once and make its count agree with the actual rows.
5. Track priority independently of implementation. Original P0 assignments remain intact;
   treasury 090 remains P2 even though it is now implemented.

This batch appends 101–104 as P1 in **Trading & desk support**, with count four. Existing treasury
081, 082, 085 and 090 retain their original identities. Independent tests require this exact batch;
generic display/evaluation/export tooling derives totals from data and actual package registration.

Observed target after the complete batch: **104 entries / 11 departments / 18 deterministic demos /
86 catalogue-only specifications**. No live-model or host badge follows from those counts.
See [the workflow guide](../docs/guides/treasury-trading.md) and [STATUS](../STATUS.md) for evidence.

Schema 1.0 snapshots are historical artifacts. They are not silently rewritten or interpreted
as a current additive catalogue. Future additions use this validation contract, not a changed magic total.
