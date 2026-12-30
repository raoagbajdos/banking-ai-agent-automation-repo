import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { findRoot, invocation } from "../launcher.mjs";

function checkout(t) {
  const root = mkdtempSync(join(tmpdir(), "banking checkout "));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  mkdirSync(join(root, "src/banking_agents"), { recursive: true });
  mkdirSync(join(root, "catalogue"));
  writeFileSync(join(root, "pyproject.toml"), "[project]\n");
  writeFileSync(join(root, "src/banking_agents/cli.py"), "");
  writeFileSync(join(root, "catalogue/catalogue.json"), "{}");
  return root;
}

test("find checkout from nested directories", (t) => {
  const root = checkout(t);
  assert.equal(findRoot(join(root, "catalogue")), root);
});

test("forward paths with spaces and shell metacharacters as literal arguments", (t) => {
  const root = checkout(t);
  const output = "runs/a file; $(untrusted)";
  const result = invocation(["--root", root, "demo", "032", "--mode", "deterministic", "--output", output], tmpdir());
  assert.equal(result.options.shell, false);
  assert.equal(result.options.cwd, tmpdir());
  assert.equal(result.args.at(-1), output);
  assert.deepEqual(result.args.slice(0, 7), ["run", "--locked", "--project", root, "banking-agent", "--root", root]);
});

test("reject unknown commands and duplicate checkout flags", (t) => {
  const root = checkout(t);
  assert.throws(() => invocation(["--root", root, "deploy"], root), /supported local command/);
  assert.throws(() => invocation(["--root", root, "--root", root, "list"], root), /exactly once/);
});

test("missing checkout fails without fetching a registry package", () => {
  assert.throws(() => invocation(["--root", "/does-not-exist", "list"], tmpdir()), /source checkout/);
});
