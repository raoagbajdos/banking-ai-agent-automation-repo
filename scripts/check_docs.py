"""Offline link/image checks for maintained Markdown; archived designs stay immutable."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)]+)\)")


def documentation_files(root: Path) -> list[Path]:
    files = set(root.glob("*.md"))
    for folder in ("docs", "agents", "packages", "adapters", "evals"):
        for path in (root / folder).rglob("*.md"):
            if (
                "docs/design" not in path.relative_to(root).as_posix()
                or path == root / "docs/design/README.md"
            ):
                files.add(path)
    files.add(root / "exports/README.md")
    return sorted(path for path in files if path.is_file())


def broken_links(root: Path) -> list[str]:
    errors = []
    for page in documentation_files(root):
        # Examples inside code fences are not actual documentation links.
        text = re.sub(r"```.*?```", "", page.read_text(), flags=re.DOTALL)
        for link in LINK.findall(text):
            target = link.strip().split(' "', 1)[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            path = (page.parent / unquote(parsed.path)).resolve()
            if not path.is_relative_to(root.resolve()) or not path.exists():
                errors.append(f"{page.relative_to(root)}: missing/unsafe local target {target}")
    return errors


def main() -> None:
    errors = broken_links(ROOT)
    if errors:
        raise SystemExit("\n".join(errors))
    print(
        f"Local links and images resolve across {len(documentation_files(ROOT))} maintained Markdown files; no external requests."
    )


if __name__ == "__main__":
    main()
