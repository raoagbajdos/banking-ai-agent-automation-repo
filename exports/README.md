# Local preview downloads

`0.1.0/` contains a source archive, static catalogue archive, ten separate personal-skill ZIPs,
checksums and a factual coverage report. These files are original synthetic engineering previews,
not published releases, Copilot installations or production-approved workflows.

Extract `banking-agent-kit-catalogue-0.1.0.zip` and open `index.html` for no-key browsing.
Each P0 page links its real editable example, evidence and standalone skill package.

For execution, extract `banking-agent-kit-source-0.1.0.zip`, read README.md and run
`uv run banking-agent demo 032 --mode deterministic`. Python 3.10+ and uv/dependencies are required.
The source snapshot and clean-run observations are in the repository's `evals/release-results.json`.

Personal skills require the preinstalled runtime documented inside each ZIP. Tenant eligibility,
installation and actual host output review are separate and unverified. No plugin or Copilot Studio
solution is included. PDF conversion, full Office visual/recalculation acceptance and domain review
remain pending. Ninety catalogue entries remain specifications.

Regenerate from reviewed source with `uv run python scripts/build_release.py` using a new release
version/destination; the builder intentionally refuses to overwrite an existing versioned directory.
No publication is performed by any of these commands.
