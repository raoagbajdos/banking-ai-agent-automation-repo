import argparse
import json
from pathlib import Path

from jsonschema import ValidationError

from .registry import package
from .runner import run


def main():
    parser = argparse.ArgumentParser(
        description="Banking Agent Kit — original synthetic, deterministic draft demonstrations"
    )
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Source checkout root")
    sub = parser.add_subparsers(dest="command", required=True)
    demo = sub.add_parser("demo", help="Run a no-key synthetic fixture")
    demo.add_argument("id", nargs="?", default="032")
    demo.add_argument("--mode", required=True, choices=["deterministic", "live"])
    demo.add_argument("--input", type=Path)
    demo.add_argument("--source-dir", type=Path)
    demo.add_argument("--brand", type=Path)
    demo.add_argument("--output", type=Path, default=Path("runs/credit-demo"))
    sub.add_parser("validate", help="Validate source packages and catalogue")
    inventory = sub.add_parser(
        "list", help="List implemented demonstrations and catalogue-only entries"
    )
    inventory.add_argument("--implemented", action="store_true")
    inventory.add_argument("--json", action="store_true")
    doctor = sub.add_parser(
        "doctor", help="Report local dependencies and explicit integration gaps"
    )
    doctor.add_argument("--json", action="store_true")
    export = sub.add_parser(
        "export-skill", help="Build a standalone personal-skill ZIP; host installation unverified"
    )
    export.add_argument("id")
    export.add_argument("--output", type=Path, required=True)
    export.add_argument("--brand", type=Path)
    site = sub.add_parser(
        "build-site", help="Build static catalogue pages and copy actual synthetic outputs"
    )
    site.add_argument("--output", type=Path, default=Path("dist/site"))
    site.add_argument("--brand", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "list":
            from .discovery import workflow_inventory

            rows = workflow_inventory(args.root)
            if args.implemented:
                rows = [row for row in rows if row["status"] == "deterministic-demo"]
            if args.json:
                print(json.dumps(rows, indent=2))
            else:
                for row in rows:
                    print(f"{row['id']}  {row['status']:<20} {row['name']}")
        elif args.command == "doctor":
            from .discovery import capability_report

            report = capability_report(args.root)
            if args.json:
                print(json.dumps(report, indent=2))
            else:
                for key, value in report.items():
                    print(f"{key}: {value}")
        elif args.command == "validate":
            from .validate import validate

            print(validate(args.root))
        elif args.command == "build-site":
            from .site import build_site

            print(build_site(args.root, args.output, brand_path=args.brand))
        elif args.command == "export-skill":
            from .exporter import export_skill

            print(export_skill(args.root, args.id, args.output, brand_path=args.brand))
        else:
            path = args.input or package(args.root, args.id) / "examples" / "input.json"
            result = run(
                args.root,
                args.id,
                path,
                args.output,
                mode=args.mode,
                source_dir=args.source_dir,
                brand_path=args.brand,
            )
            print(f"SYNTHETIC • DETERMINISTIC • {result.status.upper()} • reviewer required")
            print(f"Editable artifacts and evidence: {args.output.resolve()}")
    except (ValueError, OSError, KeyError, ValidationError) as exc:
        parser.exit(1, f"Run failed: {exc}\n")


if __name__ == "__main__":
    main()
