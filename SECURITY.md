# Security reporting and boundaries

This repository currently provides local original synthetic demonstrations. Do not use it as an
approval, funds-transfer, ledger-posting, filing or client-communication system. No such tools exist.
Do not commit secrets or real client information. Default telemetry is absent.

Report suspected vulnerabilities through the repository owner's private security-reporting route
when a hosted repository is configured. No public repository/security address has been supplied yet.
Until that route exists, share a redacted description privately with the maintainer who supplied
the checkout; avoid public disclosure of credentials, client data or exploit-bearing documents.

Useful reports describe the affected revision/workflow, minimal synthetic reproduction, expected
boundary and observed behavior. The maintainer will establish remediation and disclosure timing.

Local controls include strict input contracts and size limits, bounded datasets, Decimal arithmetic,
no arbitrary URL or code tools, escaped HTML and spreadsheet text, staging of artifacts, and
source hashes. Existing output directories are preserved. The SOP fixture has a local role filter;
it is not an authenticated enterprise retrieval service.

Any future connected deployment needs authenticated entitlement checks before retrieval and
artifact download, tenant/deal isolation and retention, plus server-enforced one-time approval
for effects. Those enterprise capabilities are currently unimplemented, not compliance claims.
