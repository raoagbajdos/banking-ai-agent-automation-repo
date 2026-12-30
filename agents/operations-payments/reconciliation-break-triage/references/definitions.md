# Original synthetic business definitions v1

Match only identical references and accounts, signed amounts within the supplied tolerance, and dates within the supplied window. A candidate must be unique on both sides. Preserve ambiguous and unmatched items; never post an adjustment. Credits are positive, debits negative in both datasets. Difference is bank minus ledger. Tolerance is explicit, capped at GBP 1.00 for this demo.

Money uses Decimal, units ones and ISO currency. Display two decimal places, ROUND_HALF_UP; threshold comparison uses unrounded amounts and explicit tolerance. Source locators are JSON pointers into the supplied fixture, version synthetic-v1 with SHA-256 integrity. Structured inputs are not evidence of OCR or model extraction. Host and domain review pending.
