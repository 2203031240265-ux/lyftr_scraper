import httpx
from bs4 import BeautifulSoup
from datetime import datetime
from app.scraper.parser import parse_sections

def static_scrape(url):
    errors = []

    try:
        res = httpx.get(url, timeout=10)
        soup = BeautifulSoup(res.text, "lxml")
    except Exception as e:
        return {
            "result": {},
            "text_length": 0
        }

    sections, text_length = parse_sections(soup, url)

    return {
        "result": {
            "url": url,
            "scrapedAt": datetime.utcnow().isoformat(),
            "meta": {
                "title": soup.title.string if soup.title else "",
                "description": "",
                "language": soup.html.get("lang") if soup.html else "en",
                "canonical": None
            },
            "sections": sections,
            "interactions": {
                "clicks": [],
                "scrolls": 0,
                "pages": [url]
            },
            "errors": errors
        },
        "text_length": text_length
    }
