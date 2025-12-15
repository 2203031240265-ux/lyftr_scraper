from bs4 import BeautifulSoup
from urllib.parse import urljoin


def parse_sections(html, base_url):
    # Accept both BeautifulSoup object and raw HTML string
    if isinstance(html, BeautifulSoup):
        soup = html
    else:
        soup = BeautifulSoup(html, "lxml")

    sections = []
    total_text = 0

    # Prefer semantic blocks
    blocks = soup.find_all(["section", "article", "main"])

    for i, block in enumerate(blocks):
        text = block.get_text(" ", strip=True)
        if not text:
            continue

        total_text += len(text)

        # ✅ Better label logic (fixes Wikipedia TOC issue)
        heading = block.find(["h1", "h2", "h3"])
        if heading:
            label = heading.get_text(strip=True)
        else:
            label = " ".join(text.split()[:6])  # first 5–6 words fallback

        # Headings
        headings = [
            h.get_text(strip=True)
            for h in block.find_all(["h1", "h2", "h3"])
        ]

        # Links (absolute URLs)
        links = []
        for a in block.find_all("a", href=True):
            links.append({
                "text": a.get_text(strip=True),
                "href": urljoin(base_url, a["href"])
            })

        # Images
        images = []
        for img in block.find_all("img", src=True):
            images.append({
                "src": urljoin(base_url, img["src"]),
                "alt": img.get("alt", "")
            })

        # Lists
        lists = []
        for ul in block.find_all(["ul", "ol"]):
            items = [li.get_text(strip=True) for li in ul.find_all("li")]
            if items:
                lists.append(items)

        # Tables (simple text extraction)
        tables = []
        for table in block.find_all("table"):
            rows = []
            for tr in table.find_all("tr"):
                row = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
                if row:
                    rows.append(row)
            if rows:
                tables.append(rows)

        sections.append({
            "id": f"section-{i}",
            "type": "section",
            "label": label,
            "sourceUrl": base_url,
            "content": {
                "headings": headings,
                "text": text[:800],
                "links": links,
                "images": images,
                "lists": lists,
                "tables": tables
            },
            "rawHtml": str(block)[:1200],
            "truncated": True
        })

    return sections, total_text
