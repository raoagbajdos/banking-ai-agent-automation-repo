import argparse
from pathlib import Path
from jsonschema import ValidationError

from .common import WorkflowError
from .registry import package
from .runner import run


def main():
    parser = argparse.ArgumentParser(description="Banking Agent Kit — original synthetic, deterministic draft demonstrations")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Source checkout root")
    sub = parser.add_subparsers(dest="command", required=True)
    demo = sub.add_parser("demo", help="Run a no-key synthetic fixture")
    demo.add_argument("id", nargs="?", default="032")
    demo.add_argument("--mode", required=True, choices=["deterministic", "live"])
    demo.add_argument("--input", type=Path)
    demo.add_argument("--source-dir", type=Path)
    demo.add_argument("--output", type=Path, default=Path("runs/credit-demo"))
    sub.add_parser("validate", help="Validate source packages and catalogue")
    export = sub.add_parser("export-skill", help="Build a standalone personal-skill ZIP; host installation unverified")
    export.add_argument("id")
    export.add_argument("--output", type=Path, required=True)
    site = sub.add_parser("build-site", help="Build static catalogue pages and copy actual synthetic outputs")
    site.add_argument("--output", type=Path, default=Path("dist/site"))
    args = parser.parse_args()
    try:
        if args.command == "validate":
            from .validate import validate
            print(validate(args.root))
        elif args.command == "build-site":
            from .site import build_site
            print(build_site(args.root, args.output))
        elif args.command == "export-skill":
            from .exporter import export_skill
            print(export_skill(args.root, args.id, args.output))
        else:
            path = args.input or package(args.root, args.id) / "examples" / "input.json"
            result = run(args.root, args.id, path, args.output, mode=args.mode, source_dir=args.source_dir)
            print(f"SYNTHETIC • DETERMINISTIC • {result.status.upper()} • reviewer required")
            print(f"Editable artifacts and evidence: {args.output.resolve()}")
    except (ValueError, OSError, KeyError, ValidationError) as exc:
        parser.exit(1, f"Run failed: {exc}\n")


if __name__ == "__main__":
    main()
