# Develop the Python repository

[Documentation index](../README.md) · [Extension guide](extending.md)

## Setup

Use Python 3.10+ and uv. Node.js 20+ is needed only for the optional launcher tests.
The current tested versions and limitations are recorded in [STATUS](../../STATUS.md).
`make` is an optional convenience for systems with Make installed. On Windows or without Make,
run the individual commands in the daily-checks table and `uv run banking-agent validate`.

```sh
uv sync --locked
uv run banking-agent doctor
make check
```

`uv.lock` pins the dependency graph. `pyproject.toml` defines dependency ranges, formatter/lint
rules and package metadata. The Python package version comes from `src/banking_agents/__init__.py`.
The private Node launcher version must match it when a new preview is prepared.

## Repository map

```text
agents/                Canonical runtime packages and business-facing task guides
src/banking_agents/    Python calculations, contracts, runners, renderers and exporters
catalogue/             Active additive 104-entry catalogue and browser behaviour
schemas/               Versioned contracts; generated and hand-authored sources documented
tests/                 Independent oracles, failure paths and distribution contracts
evals/                 Observed evaluation records and review limitations
examples/outputs/      Checked-in original synthetic artifacts
adapters/              Explicit capability report; cloud adapters remain unimplemented
packages/cli/          Private local Node launcher, without third-party dependencies
docs/                  Usage, extension and platform guides, diagrams and screenshots
docs/design/           Preserved original specification and initial authoring material
scripts/               Maintained checks, schema generation, builds and evaluation commands
exports/               Immutable versioned local preview snapshots
dist/                  Ignored working builds, screenshots and npm tarballs
```

The CLI uses source-checkout resources under `agents/`, `catalogue/` and `schemas/`.
A Python wheel contains the library; installing it alone does not install the workflow catalogue.
Use the source checkout/source archive, or supply `--root` to an existing checkout.
Standalone skill ZIPs are the separately bundled checkout-independent route.

## Daily checks

| Command | Purpose |
| --- | --- |
| `uv run ruff check .` | Imports, unused code, common errors and bug-prone constructs |
| `uv run ruff format --check .` | Deterministic Python formatting |
| `uv run python scripts/generate_schemas.py --check` | Generated contracts agree with typed sources |
| `uv run python scripts/check_docs.py` | Active local documentation links and screenshot files exist |
| `uv run pytest -q` | Arithmetic, evidence, schema, permissions/examples and failures |
| `uv run banking-agent validate` | Catalogue identity and complete safe workflow packages |
| `node --test packages/cli/test/*.test.mjs` | Optional launcher argument and root handling |

`make check` combines these checks. `make format` formats maintained Python code;
the preserved design archive and released exports are excluded. Formatter changes to exported
source modules change archive hashes; rerun isolated ZIP checks after those changes.

## Visual documentation

```sh
uv run banking-agent build-site --output dist/catalogue
uv run --group browser python scripts/check_browser.py --site dist/catalogue --screenshots docs/screenshots
```

Choose a new site path if that directory exists. Browser capture uses installed Google Chrome;
no external site, account or cloud screenshot is fabricated. The [screenshot README](../screenshots/README.md)
records scope. Mermaid diagrams render directly in GitHub Markdown.

## Builds and release preparation

```sh
uv build
uv run python scripts/check_wheel.py
uv run python scripts/check_release.py
```

The wheel check installs locked cached dependencies into a fresh environment and invokes the
installed package with an explicit checkout root; it does not imply the wheel bundles workflows.
Run the initial dependency setup first so its offline install has the required packages cached.

`scripts/build_release.py` builds versioned local source/catalogue/skill assets from the reviewed
working tree's tracked files and refuses to overwrite a version. Stage/review new source files
before building. Existing `exports/0.1.0` remains an immutable historical snapshot. The old
snapshot need not match today's source. Never update old checksums to disguise a changed archive.

The CI definition exercises offline deterministic checks; no GitHub Actions run is claimed
until it actually runs remotely. No default cloud/model job spends money or uploads user data.
