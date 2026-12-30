# Personal skills: packaging and host verification

[Documentation index](README.md) · [Workflow directory](../agents/README.md) · [Teams sharing](guides/teams.md)

**Available:** a standalone personal-skill ZIP. **Unverified:** installation and execution in
your Microsoft 365 tenant. This guide targets Microsoft 365 Copilot, not GitHub Copilot profiles.

## 1. Prove the example locally

```sh
uv sync --locked
uv run banking-agent demo 032 --mode deterministic --output runs/copilot-baseline-01
```

Inspect the DOCX, evidence and missing-information list before packaging. The fixture's PDF
request is partial without a converter. No model has run in this baseline.

## 2. Build and inspect the ZIP

Checked official guidance on 2026-12-30:

- [Build personal skills](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills)
- [Runtime package inventory](https://learn.microsoft.com/en-us/plugins/declarative-agent-skills#available-packages-and-tools)
- [Agent Skills format](https://agentskills.io/specification)

The personal ZIP has SKILL.md at its archive root, permitted resources and a bounded script.
The exporter names canonical source files and hashes in export-provenance.json. It rejects
unsafe source links, unsupported schema keywords and undeclared runtime imports.

```sh
uv run banking-agent export-skill 032 --output dist/032.zip
uv run python scripts/smoke_exports.py
```

Use a new output path if `dist/032.zip` exists. Inside the ZIP expect:

```text
SKILL.md                       Host entrypoint at archive root
instruction.md                 Canonical task rules, explicitly loaded
agent.yaml                     This project's manifest, not a Microsoft app manifest
input.schema.json              Synthetic input contract
output.schema.json             Draft and evidence contract
examples/                      Original fixture and required source files
assets/                        Original template outline
references/                    Definitions and limitations
scripts/run.py                 Standalone entrypoint
scripts/banking_agents/        Bundled permitted core dependency closure
runtime-requirements.json      Preinstalled libraries and runtime limits
export-provenance.json         Source file paths and hashes
```

The smoke test extracts each implemented workflow ZIP outside the checkout and runs with only Python 3.10
and the documented preinstalled Office libraries. Pydantic, jsonschema and the editable repository
package are absent. It compares actual results against independent expected metrics.
This is local execution evidence, not Microsoft installation or workflow verification.

## 3. Check eligibility and upload

Before attempting personal upload, confirm Microsoft Copilot Premium, personal upload availability,
organisational policy and a tenant without Information Barriers. The user has supplied no eligible
tenant session; no installation button is enabled and no tenant installation is claimed.
Do not disable information barriers as a workaround.

In an eligible tenant, use the documented Plugins → Add → Upload flow, select the ZIP,
explicitly invoke the skill with its synthetic example, and inspect the actual editable document,
evidence and failure behavior. Separately test discovery/automatic invocation in each intended surface.
Record the account prerequisites, host/configuration, package hash, fixture, result and reviewer.

## 4. Invoke and review

Select the installed skill explicitly and use a starter request such as:

> Use the credit memorandum drafting skill with its bundled original synthetic example.
> Run the deterministic script, return the editable memo and evidence, and explain missing
> information. Leave the credit decision to my reviewer.

The skill directs the host to read its canonical instructions and runtime requirements, then
run the bounded script with a new writable output directory. Download the actual files and
check the four independent expected metrics in the [quickstart](quickstart.md).
If a library/tool is unavailable, expect an explicit unsupported-runtime error rather than
an invented successful document. Separately test missing inputs, script failures and discovery.

## Other Copilot distribution routes

Skills cannot install packages or make authenticated network calls. If preinstalled packages
are absent, the script must report an unsupported runtime. The bundled script does not configure
remote connectors, tenant permissions, cloud hosting or organisational approvals.

Microsoft app/plugin packaging, Copilot Studio solutions, direct Foundry publishing and GitHub
Copilot profiles are separate products. None is implemented by this ZIP. Work IQ Dev Tools
should be reviewed before a future plugin route; no custom app manifests are fabricated here.
For an organisational plugin, start from the [current WIQD workflow](https://microsoft.github.io/wiqd/getting-started/build-a-plugin/),
then validate the actual app package and test the installed experience. No such package is included here.
