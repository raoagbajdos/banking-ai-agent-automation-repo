# Personal skills: packaging and host verification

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

The smoke test extracts each of ten ZIPs outside the checkout and runs with only Python 3.10
and the documented preinstalled Office libraries. Pydantic, jsonschema and the editable repository
package are absent. It compares actual results against independent expected metrics.
This is local execution evidence, not Microsoft installation or workflow verification.

Before attempting personal upload, confirm Microsoft Copilot Premium, personal upload availability,
organisational policy and a tenant without Information Barriers. The user has supplied no eligible
tenant session; no installation button is enabled and no tenant installation is claimed.
Do not disable information barriers as a workaround.

In an eligible tenant, use the documented Plugins → Add → Upload flow, select the ZIP,
explicitly invoke the skill with its synthetic example, and inspect the actual editable document,
evidence and failure behavior. Separately test discovery/automatic invocation in each intended surface.
Record the account prerequisites, host/configuration, package hash, fixture, result and reviewer.

Skills cannot install packages or make authenticated network calls. If preinstalled packages
are absent, the script must report an unsupported runtime. The bundled script does not configure
remote connectors, tenant permissions, cloud hosting or organisational approvals.

Microsoft app/plugin packaging, Copilot Studio solutions, direct Foundry publishing and GitHub
Copilot profiles are separate products. None is implemented by this ZIP. Work IQ Dev Tools
should be reviewed before a future plugin route; no custom app manifests are fabricated here.
