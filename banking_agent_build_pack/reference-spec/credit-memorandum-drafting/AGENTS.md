# Engineering guidance for the credit-memo package

This directory is currently a specification only. Keep that status accurate until implementation and verification are recorded.

- Preserve catalogue ID `032` and the distinction between financial facts, computed ratios and narrative opinion.
- Use the supplied definitions and original synthetic fixture; never introduce a universal approval threshold.
- Keep money and ratios precise, with documented rounding. A missing/zero denominator must produce a specific unavailable result.
- The runtime must load `instruction.md` explicitly. `AGENTS.md` is not the banker's runtime prompt.
- Keep every material figure traceable to the fixture/source and calculation record.
- After implementing, validate the three financial formulas in the example and the missing-input/error cases before generating documents.
- A changed formula or template must update the matching expected result and explanation; do not merely change assertions to accept incorrect output.
- Review rendered artifacts and keep domain and host validation statuses independent from local code validation.
