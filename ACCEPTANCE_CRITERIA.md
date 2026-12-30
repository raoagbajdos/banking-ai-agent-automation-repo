# Acceptance criteria for a banking workflow

These are proposed engineering and domain review requirements. The build pack has not implemented or passed them. They determine when a catalogue entry may become a working reference workflow.

## 1. A distinct, useful business task

- A named user and specific task, with a defined start and finish.
- Required inputs, optional inputs and source permissions.
- At least one useful, editable output: memo, workbook, register, letter or deck.
- An explicit decision boundary and owner.
- A meaningful difference from other catalogue entries: different objective, inputs, rules or deliverable, not a renamed generic prompt.
- An original synthetic example that a banking specialist can recognise as plausible.

## 2. Package completeness

Validate the manifest and input/output schemas. Check `SKILL.md` name and description, all referenced paths, relative-path safety, file formats, dependency declarations and exporter allowlists. Keep runtime instructions separate from contributor guidance. Missing assets fail the build instead of being silently omitted.

The manifest must declare business definition version, current maturity, required tools, outputs, review policy and tested platform capabilities. No API keys, private client documents or undisclosed third-party content may be in a release artifact.

An exported skill must run without the source checkout. Resolve shared-code imports by bundling permitted dependencies or declaring a supported remote tool, then smoke-test the extracted ZIP in a clean directory with the documented dependency set. Missing dependencies must fail clearly. This does not replace an actual host installation test.

## 3. Input quality and financial correctness

Each applicable case needs independently specified expected results:

| Test category | Required behavior |
| --- | --- |
| Normal case | Expected values, evidence and artifact produced |
| Missing mandatory input | Specific missing field; no invented replacement |
| Zero or invalid denominator | Explicit unavailable/invalid result; no infinite or arbitrary ratio |
| Currency/unit mismatch | Reject or convert using an approved, dated rate with lineage |
| Period/scope mismatch | Flag incomparable periods or entities; do not silently merge |
| Definition mismatch | Use supplied covenant/policy definition or stop for clarification |
| Conflicting evidence | Preserve both sources and explain what requires resolution |
| Outdated source | Identify effective dates and apply the declared freshness rule |
| Negative/unusual input | Apply a domain rule, not a generic absolute-value fix |
| Rounding and tolerances | Match the documented currency/ratio convention |

Not every category applies to every workflow. Record why a category is inapplicable rather than manufacturing irrelevant tests. Bank/insurance borrower analysis must use an appropriate sector-specific definition set.

For financial statement spreading, validate the identity and period of each statement; balance-check assets versus liabilities and equity where the source supports it. Preserve reported and adjusted measures separately. For cash-flow models, reconcile opening cash, movements and closing cash. For operations reconciliation, show why each match was proposed and preserve unmatched items.

## 4. Evidence and narrative quality

Every material factual statement and table value must be supported by an input/source locator or a calculation record. Each locator must resolve to the supplied version, page/paragraph/cell or record. Mark assumptions as assumptions and unknowns as unknowns. Do not use a high numerical confidence score to conceal absent evidence.

Evaluation separates:

1. Extraction: did the workflow recover the correct values/text?
2. Retrieval: did it find relevant, permitted, current evidence?
3. Computation: did the deterministic code apply the correct definition?
4. Narrative: does the draft faithfully express the evidence and limitations?
5. Delivery: is the resulting document usable and complete?

An expert checks narrative quality against an explicit rubric. An optional LLM judge may support triage but cannot establish numerical or legal correctness. Calibrate any automated rubric against human-reviewed cases.

## 5. Permission and workflow behavior

For connected deployments, test unauthorised users, cross-tenant/cross-deal access, stale permissions, prompt instructions embedded in documents, arbitrary recipient/URL substitution, tool timeouts and partial failure. Source permissions must be enforced before content reaches the model. Logs, cached results, memory and downloads must obey the same separation.

If external action connectors are included, prove that a model cannot approve its own action, a changed payload invalidates approval, an expired/replayed approval fails, and retries do not duplicate the effect. If action connectors are absent, assert that the public workflow exposes only the declared read/draft tools.

A failed tool must produce a visible partial/failed outcome. It must not leave the user with a successful-looking document containing fabricated completion statements.

## 6. Artifact quality

- The artifact is the actual requested format with an accurate MIME type.
- DOCX/PPTX/XLSX files are editable; PDF exports are real and separately identified.
- Tables and chart values agree with structured results and displayed units.
- Workbooks have documented formulas, assumptions and checks; recalculation behavior is verified.
- Word/PDF page breaks, headers and footnotes are legible.
- Slides have no clipped text, overflowing tables or misleading charts.
- Evidence references and unresolved questions are present.
- Synthetic examples and draft status are visible.
- Download permissions, expiration and retention match the selected deployment.

## 7. Honest platform verification

| Evidence obtained | Permitted claim |
| --- | --- |
| Schema and file checks only | Source validated |
| Built ZIP inspected and platform validator passed | Package validated for named toolchain |
| Install/import in target environment | Installation verified in that environment |
| Representative input produced checked output there | Workflow verified for that host/configuration |
| Organisation approved its deployment | Approved by that organisation for its stated scope |

Never infer the last three from a mock run, a valid manifest or a screenshot. Offline CI and live integration results must be reported separately. Missing credentials are a documented integration gap, not an excuse to invent a test result.

Track implementation, offline validation, live model validation, domain review and host validation independently. Offline demos establish runnable calculations and rendering; claims about a working agent additionally require actual model behavior to be evaluated. If a domain expert is unavailable, keep domain review pending and continue independent implementation without claiming expert acceptance.

## 8. Contributor and release acceptance

A new workflow PR should include a business description, definitions, source provenance, synthetic inputs, expected outputs, meaningful edge cases and a tested contribution path. Reviewers should be able to reproduce the result from the documented command and versioned dependencies.

Release metrics should include catalogue count, runnable workflow count, live model evaluation count, verified target combinations, first-run completion, measured latency/cost where available, and known failures. Do not equate 100 folders, 100 manifests or 100 prompts with 100 verified workflows.

Stop optional testing once the concrete acceptance gate is satisfied. Broaden testing only to resolve an identified risk or cover a newly supported integration.

## Additive treasury/trading preview acceptance

The original ordered catalogue core remains immutable; validated additions may extend it.
Current 0.3.0 scope is 104 specifications, with 18 deterministic implementations. New IDs
101–104 remain P1 and existing 090 remains P2; priority does not imply implementation status.
Independent tests must protect original identities/order and the eight implemented additions.
Native masters, completed examples, field dictionaries and source-linked financial oracles
must agree. Test missing/stale data, source scope, amendments/cancellations, signed execution
cost and tolerances independently. Branding must preserve financial results, evidence and
review state. Export checks include treasury/trading outside the checkout under default and
custom profiles. Label native-content HTML previews accurately and retain source hashes.
External Office recalculation, human domain review and host integration cannot be inferred
from these local engineering checks.
