import { existsSync, readFileSync } from "node:fs";
import { dirname, join, parse, resolve } from "node:path";

export const commands = new Set(["list", "doctor", "demo", "validate", "export-skill", "build-site"]);

function isCheckout(root) {
  return existsSync(join(root, "pyproject.toml")) &&
    existsSync(join(root, "catalogue", "catalogue.json")) &&
    existsSync(join(root, "src", "banking_agents", "cli.py"));
}

export function findRoot(cwd) {
  let candidate = resolve(cwd);
  while (true) {
    if (isCheckout(candidate)) return candidate;
    if (candidate === parse(candidate).root) break;
    candidate = dirname(candidate);
  }
  throw new Error("Source checkout not found. Pass --root /path/to/banking-agent-kit. The local tarball does not bundle Python or workflows.");
}

export function invocation(args, cwd) {
  const forwarded = [];
  let root;
  for (let index = 0; index < args.length; index += 1) {
    if (args[index] === "--root") {
      if (root || !args[index + 1] || args[index + 1].startsWith("--")) throw new Error("Provide --root exactly once with a checkout path.");
      root = resolve(cwd, args[++index]);
    } else {
      forwarded.push(args[index]);
    }
  }
  if (!commands.has(forwarded[0])) throw new Error("Choose a supported local command: " + [...commands].join(", "));
  root ??= findRoot(cwd);
  if (!isCheckout(root)) throw new Error("--root must point to a Banking Agent Kit source checkout.");
  return {
    command: "uv",
    args: ["run", "--locked", "--project", root, "banking-agent", "--root", root, ...forwarded],
    options: { cwd, stdio: "inherit", shell: false },
  };
}

export function packageVersion() {
  return JSON.parse(readFileSync(new URL("./package.json", import.meta.url), "utf8")).version;
}
