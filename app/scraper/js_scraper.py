from playwright.sync_api import sync_playwright
from datetime import datetime
from app.scraper.parser import parse_sections

def js_scrape(url):
    errors = []
    pages = [url]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            page.goto(url, wait_until="networkidle", timeout=20000)

            for _ in range(3):
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(2000)

            html = page.content()
        except Exception as e:
            errors.append({"message": str(e), "phase": "render"})
            html = ""

        browser.close()

    sections, _ = parse_sections(html, url)

    return {
        "result": {
            "url": url,
            "scrapedAt": datetime.utcnow().isoformat(),
            "meta": {
                "title": "",
                "description": "",
                "language": "en",
                "canonical": None
            },
            "sections": sections,
            "interactions": {
                "clicks": ["scroll"],
                "scrolls": 3,
                "pages": pages
            },
            "errors": errors
        }
    }
