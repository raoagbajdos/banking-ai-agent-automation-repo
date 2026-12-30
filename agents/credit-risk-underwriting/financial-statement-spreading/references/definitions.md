# Original synthetic business definitions v1

This fixture supplies structured lines, not OCR. Require entity, currency, period and unit agreement and explicit approved account mapping. Sum mapped amounts; assets minus liabilities minus equity must fall within supplied tolerance. Positive reported balances only in this fictional convention; unsupported negative balances require clarification. Reported profit is revenue minus supplied expenses, without adjustments or annualisation.

Money uses Decimal, units ones and ISO currency. Display two decimal places, ROUND_HALF_UP; threshold comparison uses unrounded amounts and explicit tolerance. Source locators are JSON pointers into the supplied fixture, version synthetic-v1 with SHA-256 integrity. Structured inputs are not evidence of OCR or model extraction. Host and domain review pending.
