"""Optional actual browser checks. Run with uv run --group browser python scripts/check_browser.py."""
from importlib.metadata import version
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright
from banking_agents.common import write_json

ROOT = Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument("--site",type=Path,default=ROOT/"dist/site")
args=parser.parse_args()
site=args.site.resolve()
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width":1440,"height":1100})
    errors=[]
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto((site/"index.html").as_uri())
    assert page.locator(".card").count()==100
    page.locator("#search").fill("credit memorandum")
    assert page.locator(".card").count()==1
    assert "032" in page.locator(".card").inner_text()
    page.locator("#search").fill("")
    page.locator("#maturity").select_option("deterministic-demo")
    assert page.locator(".card").count()==10
    page.locator("#output_format").select_option("pptx")
    assert page.locator(".card").count()==3
    page.locator("#department").select_option("Corporate banking & relationship management")
    assert page.locator(".card").count()==3
    page.locator("#host").select_option("Local Python")
    assert page.locator(".card").count()==3
    page.locator("#input_format").select_option("JSON")
    assert page.locator(".card").count()==3
    for key in ("maturity","output_format","department","host","input_format"):
        page.locator("#"+key).select_option("")
    (ROOT/"dist/previews").mkdir(parents=True,exist_ok=True)
    page.screenshot(path=str(ROOT/"dist/previews/catalogue-desktop.png"))
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.screenshot(path=str(ROOT/"dist/previews/catalogue-mobile.png"),full_page=False)
    page.goto((site/"032.html").as_uri())
    assert page.get_by_role("link",name="credit-memo.docx").count()==1
    assert not errors,errors
    write_json(ROOT/"evals/browser-results.json",{"checked_date":"2026-12-30","browser":browser.version,"playwright":version("playwright"),"checks":["100 cards","task search","department filter","input filter","output filter","maturity filter","host filter","mobile horizontal fit","actual credit DOCX link","no JavaScript errors"],"first_use_non_engineer":"not-observed"})
    browser.close()
print("Browser catalogue checks passed; no non-engineer usability result inferred.")
