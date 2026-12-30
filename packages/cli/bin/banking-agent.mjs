#!/usr/bin/env node
import { spawnSync } from "node:child_process";
import { commands, invocation, packageVersion } from "../launcher.mjs";

const args = process.argv.slice(2);
if (!args.length || args.includes("--help") || args.includes("-h")) {
  console.log(`Banking Agent Kit local launcher ${packageVersion()}

Usage: banking-agent [--root <source-checkout>] <command> [Python CLI options]
Commands: ${[...commands].join(", ")}

Requires Node.js 20+, uv, Python 3.10+ and the source checkout.
Pass --mode deterministic explicitly for demo. No cloud service is started.
Use 'uv run banking-agent <command> --help' for command-specific options.
This private package is used from a local tarball; no registry name is claimed.`);
} else if (args[0] === "--version") {
  console.log(packageVersion());
} else {
  try {
    const { command, args: childArgs, options } = invocation(args, process.cwd());
    const result = spawnSync(command, childArgs, options);
    if (result.error?.code === "ENOENT") throw new Error("uv is required. Install uv using https://docs.astral.sh/uv/ and retry.");
    if (result.error) throw result.error;
    process.exitCode = result.status ?? 1;
  } catch (error) {
    console.error(`Launcher failed: ${error.message}`);
    process.exitCode = 1;
  }
}
