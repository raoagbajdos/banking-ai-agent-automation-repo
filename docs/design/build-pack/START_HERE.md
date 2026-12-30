# Start here — Banking Agent Kit build pack

This archive contains a researched design and an implementation prompt for Codex. It is **not a Copilot installation ZIP** and is not a repository of 100 implemented agents.

## Use it

1. Read `BANKING_AGENT_BLUEPRINT.md` for the product and architecture decisions.
2. Review `USE_CASE_CATALOGUE.md`, or filter `catalogue.csv`. The JSON is the machine-readable source for all 100 entries.
3. Put the pack in the Git repository where you want Codex to work.
4. Give Codex `CODEX_BUILD_PROMPT.md` and ask it to execute the instruction, retaining the catalogue and acceptance criteria.
5. Review the first integrated demonstration before broadening the implementation. The prompt then continues toward all 100 workflows in batches.

## Included

| File or folder | Contents |
| --- | --- |
| `BANKING_AGENT_BLUEPRINT.md` | Product design, architecture, rollout and adoption plan |
| `CODEX_BUILD_PROMPT.md` | Complete implementation instruction |
| `catalogue.json` | 100 structured workflow contracts |
| `catalogue.csv` | The same catalogue for filtering and editing |
| `USE_CASE_CATALOGUE.md` | Readable tables and detailed per-workflow contracts |
| `PLATFORM_COMPATIBILITY.md` | Microsoft, AWS, skills, MCP and packaging notes with official sources |
| `ACCEPTANCE_CRITERIA.md` | Meaningful correctness, artifact and integration checks |
| `reference-spec/` | Credit-memo example manifest, instructions, schemas, original synthetic facts and expected arithmetic |

## What has been checked in this pack

- Exactly 100 unique workflow IDs/slugs and ten departments with ten workflows each.
- Exactly ten P0 implementation candidates.
- CSV and JSON catalogue consistency.
- Reference JSON schema validity and the sample input against its schema.
- Sample credit calculations and source identifiers.
- Required reference files and archive contents.

Microsoft/AWS deployments, Copilot installation, npm publication, live model behavior and domain expert review have not been performed. The platform notes describe documented capabilities checked on 30 December 2026; implementation must verify the current toolchain and intended tenant.

The project name is provisional. Choose the GitHub owner, repository name and visibility before publication, and verify package ownership before publishing runnable npm installation commands.
