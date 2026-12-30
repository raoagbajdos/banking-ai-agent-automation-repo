# Local Node / npx launcher

[Documentation index](../../docs/README.md) · [Python quickstart](../../docs/quickstart.md)

This dependency-free Node wrapper delegates to the locked Python project with `shell: false`.
It supports `list`, `doctor`, `demo`, `validate`, `export-skill` and `build-site`.
Requires **Node.js 20+, npm/npx, uv, Python 3.10+ and this source checkout**.
Outputs are relative to the caller's working directory; `--root` selects the source checkout.

The package is `private: true`. These commands use a **local tarball**, without relying on
an unverified registry name. Nothing needs to be published to npm.

## 1. Prepare Python

From the repository root:

```sh
uv sync --locked
node packages/cli/bin/banking-agent.mjs doctor
```

Inside the checkout the launcher discovers the root. From elsewhere pass
`--root /absolute/path/to/checkout`.

## 2. Pack locally

```sh
mkdir -p dist/npm
npm pack ./packages/cli --pack-destination ./dist/npm --ignore-scripts
```

This creates `dist/npm/banking-agent-kit-local-cli-0.2.0.tgz` containing the Node wrapper,
README and licence. It does not contain Python, workflows or client files.
The directory-creation command above uses a POSIX shell. In PowerShell use
`New-Item -ItemType Directory -Force dist/npm` instead; the npm and npx commands are the same.

## 3. Run with npx

```sh
npx --offline --yes --package ./dist/npm/banking-agent-kit-local-cli-0.2.0.tgz banking-agent list --implemented
npx --offline --yes --package ./dist/npm/banking-agent-kit-local-cli-0.2.0.tgz banking-agent demo 032 --mode deterministic --output runs/npx-credit-01
```

`--offline` applies to npm's local-package execution. uv may need to download Python
dependencies if step 1 was skipped. No live model or cloud route is invoked.
From an unrelated directory use absolute paths:

```text
npx --offline --yes --package /absolute/path/to/banking-agent-kit-local-cli-0.2.0.tgz banking-agent --root /absolute/path/to/checkout list --implemented
```

Replace those placeholders with your real local paths. Missing uv or a missing checkout fails
clearly. Python failures propagate. The launcher cannot install tenant skills or host a service.

## Test and publication boundary

```sh
node --test packages/cli/test/*.test.mjs
```

Tests cover discovery, literal argument forwarding, paths containing spaces/metacharacters and
unsupported commands. Packed-tarball execution is recorded in STATUS.
See [npm exec / npx](https://docs.npmjs.com/cli/v11/commands/npm-exec/) for npm behaviour.
A public package would require an authorised owner/scope, verified registry ownership,
supported-machine checks and a versioned publication. No public `npx banking-agent-kit` command
is advertised.
