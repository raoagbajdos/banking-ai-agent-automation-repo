"""Check the actual local catalogue and capture reproducible documentation screenshots."""

import argparse
import json
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

from playwright.sync_api import sync_playwright

from banking_agents.common import digest, write_json

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=ROOT / "dist/catalogue")
    parser.add_argument("--screenshots", type=Path, default=ROOT / "dist/previews")
    parser.add_argument(
        "--office-preview",
        action="store_true",
        help="Capture the checked-in DOCX using macOS Quick Look",
    )
    args = parser.parse_args()
    site = args.site.resolve()
    screenshots = args.screenshots.resolve()
    if not (site / "index.html").is_file():
        parser.error("Build the local catalogue first with banking-agent build-site")
    screenshots.mkdir(parents=True, exist_ok=True)
    captures = []
    catalogue = json.loads((ROOT / "catalogue/catalogue.json").read_text())
    rows = catalogue["use_cases"]
    demos = [row for row in rows if row["implementation_status"] == "deterministic-demo"]
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 1100})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))

        def capture(name: str, source: str, *, full_page: bool = False) -> None:
            target = screenshots / name
            page.screenshot(path=str(target), full_page=full_page)
            captures.append(
                {
                    "image": name,
                    "image_sha256": digest(target),
                    "source": source,
                    "source_sha256": digest(
                        Path(source) if Path(source).is_absolute() else site / source
                    ),
                    "viewport": page.viewport_size,
                    "full_page": full_page,
                }
            )

        page.goto((site / "index.html").as_uri())
        assert page.locator(".card").count() == len(rows)
        capture("catalogue-desktop.png", "index.html")
        page.locator("#search").fill("credit memorandum")
        assert page.locator(".card").count() == 1
        assert "032" in page.locator(".card").inner_text()
        capture("catalogue-search.png", "index.html")
        page.locator("#search").fill("")
        page.locator("#maturity").select_option("deterministic-demo")
        assert page.locator(".card").count() == len(demos)
        page.locator("#output_format").select_option("pptx")
        assert page.locator(".card").count() == sum(
            any(output["format"] == "pptx" for output in row["outputs"]) for row in demos
        )
        page.locator("#department").select_option("Corporate banking & relationship management")
        assert page.locator(".card").count() == 3
        page.locator("#host").select_option("Local Python")
        assert page.locator(".card").count() == 3
        page.locator("#input_format").select_option("JSON")
        assert page.locator(".card").count() == 3
        for key in ("maturity", "output_format", "department", "host", "input_format"):
            page.locator("#" + key).select_option("")
        for department, image_name in [
            ("Treasury, markets & liquidity", "treasury-catalogue.png"),
            ("Trading & desk support", "trading-catalogue.png"),
        ]:
            page.locator("#department").select_option(department)
            page.locator("#maturity").select_option("deterministic-demo")
            assert page.locator(".card").count() == sum(
                row["department"] == department for row in demos
            )
            capture(image_name, "index.html", full_page=True)
        page.locator("#department").select_option("")
        page.locator("#maturity").select_option("")
        page.set_viewport_size({"width": 390, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        capture("catalogue-mobile.png", "index.html")
        page.set_viewport_size({"width": 1440, "height": 1100})
        page.goto((site / "032.html").as_uri())
        assert page.get_by_role("link", name="credit-memo.docx").count() == 1
        capture("credit-workflow.png", "032.html")
        for wid, image_name in [
            ("081", "liquidity-preview.png"),
            ("101", "pnl-preview.png"),
            ("090", "committee-preview.png"),
            ("081-fictional", "liquidity-fictional-preview.png"),
        ]:
            preview = ROOT / "examples/previews" / f"{wid}.html"
            metadata = json.loads(preview.with_suffix(".source.json").read_text())
            native = ROOT / metadata["source_path"]
            assert digest(native) == metadata["source_sha256"]
            page.goto(preview.as_uri())
            assert "HTML preview" in page.inner_text("body")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            capture(image_name, str(preview))
            captures[-1]["source"] = str(preview.relative_to(ROOT))
            captures[-1]["native_content"] = metadata
        assert not errors, errors
        browser_version = browser.version
        browser.close()

    if args.office_preview:
        if not shutil.which("qlmanage"):
            parser.error("--office-preview requires macOS Quick Look; omit the option elsewhere")
        source = ROOT / "examples/outputs/032/credit-memo.docx"
        with tempfile.TemporaryDirectory(prefix="banking-doc-preview-") as temporary:
            subprocess.run(
                ["qlmanage", "-t", "-s", "1200", "-o", temporary, str(source)],
                check=True,
                capture_output=True,
                timeout=45,
            )
            image = Path(temporary) / "credit-memo.docx.png"
            if not image.is_file():
                raise RuntimeError("Quick Look did not produce the expected PNG")
            target = screenshots / "credit-memo.png"
            shutil.copyfile(image, target)
        captures.append(
            {
                "image": target.name,
                "image_sha256": digest(target),
                "source": str(source.relative_to(ROOT)),
                "source_sha256": digest(source),
                "tool": "macOS Quick Look; first page only",
            }
        )

    metadata = {
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "browser": browser_version,
        "playwright": version("playwright"),
        "scope": "local original synthetic examples; no tenant/cloud screenshots",
        "captures": captures,
    }
    write_json(screenshots / "capture.json", metadata)
    write_json(
        ROOT / "evals/browser-results.json",
        {
            "checked_date": datetime.now(timezone.utc).date().isoformat(),
            "browser": browser_version,
            "playwright": version("playwright"),
            "checks": [
                f"{len(rows)} cards",
                f"{len(demos)} deterministic demo cards",
                "treasury and trading department views",
                "four labelled native-content HTML previews with verified source hashes",
                "task search",
                "department filter",
                "input filter",
                "output filter",
                "maturity filter",
                "host filter",
                "mobile horizontal fit",
                "actual credit DOCX link",
                "no JavaScript errors",
            ],
            "first_use_non_engineer": "not-observed",
        },
    )
    print(f"Browser checks passed; {len(captures)} actual local captures written to {screenshots}.")


if __name__ == "__main__":
    main()
