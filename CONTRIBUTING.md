# Contributing

Banking specialists can improve definitions, original synthetic fixtures and edge cases.
Designers can improve editable templates and document readability. Engineers can contribute
bounded business functions and explicit adapters. Evaluators can add independent oracles,
adversarial records and reproducible host observations.

Read AGENTS.md, ACCEPTANCE_CRITERIA.md and the workflow package guidance.
Use a branch, preserve catalogue IDs and departmental groups, and keep changes focused.
Every new runnable workflow needs typed input/output schemas, source provenance,
an original normal and difficult fixture, independently specified expected values,
editable output, calculation/evidence tests and an explicit reviewer boundary.
Do not copy confidential credit papers, client correspondence, proprietary rulebooks or branded decks.

```sh
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run python scripts/generate_schemas.py --check
uv run python scripts/check_docs.py
uv run pytest -q
uv run banking-agent validate
uv run python scripts/evaluate.py
```

For exporter changes also run `uv run python scripts/smoke_exports.py`.
That sets up a clean local environment with only documented host libraries, and then runs
the extracted skills without the source checkout. Setup may download packages; skill runtime has no network code.
Browser checks are optional: build the static site, then run
`uv run --group browser python scripts/check_browser.py` with an installed Google Chrome.

Keep implementation, offline validation, model evaluation, domain review and host evidence separate.
A banking specialist must review financial/regulatory definitions and fixtures before maturity
is raised beyond a deterministic engineering demo. A contributor cannot certify an organisation's deployment.
Record actual versions, fixture hashes, scope, reviewer and observed outcomes, including failures.

See the [developer guide](docs/guides/development.md) and [extension walkthrough](docs/guides/extending.md).
Run the optional Node launcher tests with `node --test packages/cli/test/*.test.mjs` and the
packed local npx check with `uv run python scripts/check_npx.py` after launcher changes.

Do not rerun the archived initial bootstrap/package-authoring scripts over existing packages;
they deliberately refuse overwrite. Change canonical sources and regenerate only their declared derivatives.


## Refresh generated examples and featured screenshots

When changing a featured workflow, renderer, branding or native template definition, regenerate
its completed examples and affected captures in the same PR. Do not edit expected numbers to
match the implementation: preserve independent oracles and review calculation differences.

```sh
uv run python scripts/build_templates.py
uv run python scripts/refresh_examples.py
uv run banking-agent build-site --output dist/catalogue
uv run --group browser python scripts/check_browser.py --site dist/catalogue --screenshots docs/screenshots --office-preview
```

Use a fresh site output directory when needed. Omit `--office-preview` off macOS and retain the
previously labelled Word capture; never replace it with an unlabelled approximation. Review new
images for clipping and readability. Capture metadata binds native and image hashes and records
whether a view is HTML or native Quick Look. Run the export smoke checks after asset changes.
[Template fields](templates/README.md) and [branding rules](branding/README.md) explain editable
masters versus generated outputs. No external Office recalculation or host certification is implied.
