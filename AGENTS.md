# Maintaining Banking Agent Kit

Preserve catalogue IDs, departmental groups, original build-pack specifications and user work.
Read `ACCEPTANCE_CRITERIA.md`, `STATUS.md` and package guidance before changing a workflow.
Use Decimal arithmetic and explicit definitions; never infer financial approval from a ratio.
Runtime business instructions live in `instruction.md` and must be explicitly loaded.
Every material figure needs source or calculation lineage. Keep synthetic/mock labels visible.
Track implementation, offline checks, live model, domain and host validation separately.
Never commit secrets or client data. Default execution is local read/draft only.
Run `uv run pytest` and `uv run banking-agent validate` after substantive changes.
Run Ruff lint/format checks, generated-schema checks and `scripts/check_docs.py` for maintained
code and documentation. `make check` combines these with local Node tests (Node 20+).
Preserve `docs/design/` and `exports/0.1.0/` as archival material; do not reformat or silently
rewrite old release assets. The private Node package is local-only; never suggest an unverified
public npm name. Cloud/Teams guides must distinguish documented routes from tested integrations.
Commit coherent local milestones; update PLAN, STATUS and REPORT with actual evidence.
