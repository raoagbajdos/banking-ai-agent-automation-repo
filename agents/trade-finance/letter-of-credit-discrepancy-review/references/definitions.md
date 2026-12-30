# Original synthetic business definitions v1

Use only supplied terms, never embed ICC rules. Check amount, beneficiary, latest shipment date, expiry, explicit presentation interval and required document types. Dates are inclusive; presentation must not precede shipment. Nonempty amendments require consolidated checker-approved terms rather than silently choosing a version. Output is not a refusal, issuance, waiver, legal conclusion or payment decision.

Money uses Decimal, units ones and ISO currency. Display two decimal places, ROUND_HALF_UP; threshold comparison uses unrounded amounts and explicit tolerance. Source locators are JSON pointers into the supplied fixture, version synthetic-v1 with SHA-256 integrity. Structured inputs are not evidence of OCR or model extraction. Host and domain review pending.
