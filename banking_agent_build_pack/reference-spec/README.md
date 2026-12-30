# Reference specification: credit memorandum drafting

This directory illustrates the proposed package contract for catalogue entry **032**. It is a **design example**, not an installed or executable skill, bank-approved template or Microsoft package.

The instructions, schemas, original synthetic facts and expected arithmetic are concrete. Implementing the runner, renderers, editable DOCX/PDF templates and host exporters is part of the Codex build task. The Markdown memo outline specifies the desired document structure; it is not being passed off as a Word template.

The simple example is an industrial borrower. It intentionally does not claim to support financial-institution borrowers, regulatory capital calculations, credit scoring or a complete underwriting decision.

Expected arithmetic from the fictional facts:

| Measure | Calculation | Expected result |
| --- | --- | --- |
| Net debt | GBP 54m debt less GBP 9m unrestricted cash | GBP 45m |
| Net leverage | GBP 45m net debt / GBP 18m EBITDA | 2.50x |
| Interest coverage | GBP 15m EBIT / GBP 3m interest expense | 5.00x |
| Covenant ratio headroom | 3.00x maximum less 2.50x observed | 0.50x |

The illustrative ratio is within the **fictional supplied** covenant limit. That arithmetic does not prove compliance with a real agreement or justify credit approval. Missing maturity, collateral, cash-flow and policy information remains explicit.

The finished implementation should also cover missing EBITDA, zero interest expense, inconsistent currency/period, disputed debt definitions and contradictory evidence. See the full acceptance criteria in the build pack.
