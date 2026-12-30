# Package engineering: 001

Inherit root instructions. Preserve this distinct objective and stable ID.

Match only identical references and accounts, signed amounts within the supplied tolerance, and dates within the supplied window. A candidate must be unique on both sides. Preserve ambiguous and unmatched items; never post an adjustment. Credits are positive, debits negative in both datasets. Difference is bank minus ledger. Tolerance is explicit, capped at GBP 1.00 for this demo.

Meaningful checks: ambiguous duplicate reference; negative debit signs; amount outside tolerance; date-window mismatch; duplicate IDs; currency/account mismatch.

Keep the independent expected oracle and source pointers. Never elevate domain or host status from local tests.
