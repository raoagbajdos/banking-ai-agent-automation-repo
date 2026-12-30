"""Check the actual local catalogue and capture reproducible documentation screenshots."""

import argparse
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
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 1100})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))

        def capture(name: str, source: str) -> None:
            target = screenshots / name
            page.screenshot(path=str(target))
            captures.append(
                {
                    "image": name,
                    "image_sha256": digest(target),
                    "source": source,
                    "source_sha256": digest(site / source),
                    "viewport": page.viewport_size,
                }
            )

        page.goto((site / "index.html").as_uri())
        assert page.locator(".card").count() == 100
        capture("catalogue-desktop.png", "index.html")
        page.locator("#search").fill("credit memorandum")
        assert page.locator(".card").count() == 1
        assert "032" in page.locator(".card").inner_text()
        capture("catalogue-search.png", "index.html")
        page.locator("#search").fill("")
        page.locator("#maturity").select_option("deterministic-demo")
        assert page.locator(".card").count() == 10
        page.locator("#output_format").select_option("pptx")
        assert page.locator(".card").count() == 3
        page.locator("#department").select_option("Corporate banking & relationship management")
        assert page.locator(".card").count() == 3
        page.locator("#host").select_option("Local Python")
        assert page.locator(".card").count() == 3
        page.locator("#input_format").select_option("JSON")
        assert page.locator(".card").count() == 3
        for key in ("maturity", "output_format", "department", "host", "input_format"):
            page.locator("#" + key).select_option("")
        page.set_viewport_size({"width": 390, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        capture("catalogue-mobile.png", "index.html")
        page.set_viewport_size({"width": 1440, "height": 1100})
        page.goto((site / "032.html").as_uri())
        assert page.get_by_role("link", name="credit-memo.docx").count() == 1
        capture("credit-workflow.png", "032.html")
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
                "100 cards",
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
