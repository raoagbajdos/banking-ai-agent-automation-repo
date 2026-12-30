"""Small explicit release-file and high-confidence secret checks; not a certification."""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = [
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(rb"(?:ghp_|github_pat_)[A-Za-z0-9_]{30,}"),
    re.compile(rb"AKIA[0-9A-Z]{16}"),
]
FORBIDDEN = {".env", ".DS_Store", ".auth", "client-data", "__pycache__", ".venv"}


def check(paths):
    count = 0
    for relative in paths:
        path = ROOT / relative
        if path.is_symlink() or FORBIDDEN & set(Path(relative).parts):
            raise RuntimeError(f"Unsafe release path: {relative}")
        if not path.is_file():
            continue
        payload = path.read_bytes()
        if any(p.search(payload) for p in PATTERNS):
            # Print the filename, never the matching credential.
            raise RuntimeError(f"Potential credential in release file: {relative}")
        count += 1
    return count


if __name__ == "__main__":
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    count = check([p for p in tracked if p])
    print(
        f"{count} tracked files checked for unsafe paths and selected credential patterns. No certification implied."
    )
