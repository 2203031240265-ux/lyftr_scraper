Static vs JS Fallback

Strategy: Attempt static scraping first using requests + BeautifulSoup. If extracted text length is below a heuristic threshold or key content is missing, fall back to Playwright for JS-rendered pages.

Wait Strategy for JS

Details: Playwright waits for network idle and key selectors before extracting HTML to ensure dynamic content is loaded.

Click & Scroll Strategy

Click flows implemented: Basic interaction logging (e.g., scroll trigger).

Scroll / pagination approach: Scroll down the page multiple times to load additional content (depth ≥ 3).

Stop conditions: Maximum scroll depth or timeout.

Section Grouping & Labels

Grouping: Uses semantic landmarks (section, article, main).

Labels: Uses the first heading (h1–h3) if present; otherwise derives from the first 5–6 words of section text.

Noise Filtering & Truncation

Filtering: Relies on semantic blocks; obvious overlays are not targeted explicitly.

Truncation: rawHtml is truncated to a fixed character limit and truncated is set to true.