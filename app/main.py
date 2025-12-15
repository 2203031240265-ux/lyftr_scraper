from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles


from app.scraper.static_scraper import static_scrape
from app.scraper.js_scraper import js_scrape

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")

class ScrapeRequest(BaseModel):
    url: str

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/scrape")
def scrape(data: ScrapeRequest):
    result = static_scrape(data.url)

    if result["text_length"] < 300:
        result = js_scrape(data.url)

    return result["result"]
