# Workflow directory

[Run a workflow](../docs/quickstart.md) · [Extend one](../docs/guides/extending.md) · [Copilot](../docs/copilot.md)

These ten packages run in **explicit deterministic synthetic mode**. Each has a business guide,
schemas, runtime instructions, normal/difficult inputs and independent expected values.
Domain review is pending; these are not evaluated live-model agents.

| ID | Task guide | Editable output | Main review boundary |
| --- | --- | --- | --- |
| 001 | [Reconciliation triage](operations-payments/reconciliation-break-triage/README.md) | XLSX, DOCX | No ledger posting |
| 008 | [SOP assistant](operations-payments/operations-sop-assistant/README.md) | HTML, DOCX | Operator owns controlled steps |
| 012 | [LC discrepancy review](trade-finance/letter-of-credit-discrepancy-review/README.md) | XLSX, DOCX | Qualified checker owns refusal/waiver |
| 021 | [Meeting preparation](corporate-banking-relationship-management/client-meeting-preparation/README.md) | DOCX, PPTX | Manager validates talking points |
| 022 | [Annual review](corporate-banking-relationship-management/annual-relationship-review/README.md) | DOCX, PPTX | Owner approves commercial plan |
| 027 | [Portfolio summary](corporate-banking-relationship-management/weekly-relationship-portfolio-summary/README.md) | PPTX, XLSX | Lead authorises client actions |
| 031 | [Statement spreading](credit-risk-underwriting/financial-statement-spreading/README.md) | XLSX | Analyst verifies mapping |
| 032 | [Credit memorandum](credit-risk-underwriting/credit-memorandum-drafting/README.md) | DOCX | Credit officer owns decision; PDF unavailable |
| 033 | [Covenant checks](credit-risk-underwriting/covenant-monitoring-and-certificate-checks/README.md) | XLSX, DOCX | Specialist verifies definitions |
| 091 | [KYC completeness](compliance-controls-reporting/kyc-document-completeness-review/README.md) | XLSX, DOCX | Completeness is not clearance |

```sh
uv run banking-agent demo 001 --mode deterministic --output runs/reconciliation-02
```

Every run also produces `result.json`, `evidence.json` and `run.json`. The other 90
[catalogue entries](../catalogue/catalogue.json) are specifications and cannot run yet.
`README.md` explains the task; `instruction.md` owns runtime rules; `SKILL.md` is the
host entrypoint; `AGENTS.md` governs engineering changes.
