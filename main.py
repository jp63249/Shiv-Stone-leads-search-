import os, re
from typing import Optional
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Shiv Stone Leads Search API", version="0.3.0")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"], allow_headers=["*"]
)

GOOGLE_API_KEY = os.getenv("GOOGLE_CSE_API_KEY", "")
GOOGLE_CX = os.getenv("GOOGLE_CSE_CX", "")

class SearchRequest(BaseModel):
    country: str = ""
    buyer_type: str = "Importer"
    product: str = "Natural Akik / Agate Stone"
    limit: int = Field(default=20, ge=1, le=30)

def clean_domain(url: str) -> str:
    m = re.match(r"^https?://([^/]+)", url or "", re.I)
    return (m.group(1).lower().removeprefix("www.") if m else "")

def company_name(title: str) -> str:
    return re.split(r"\s(?:\||-|–|:)\s", title or "")[0][:160].strip()

def score_result(title: str, snippet: str):
    text = (title + " " + snippet).lower()
    terms = {
        "agate": 3, "akik": 4, "gemstone": 2, "mineral": 2,
        "crystal": 2, "wholesale": 2, "import": 2, "distributor": 2,
        "jewellery": 1, "jewelry": 1, "stone": 1
    }
    score = sum(weight for term, weight in terms.items() if term in text)
    label = "Strong topic match" if score >= 7 else ("Possible match" if score >= 4 else "Review")
    priority = "High" if score >= 7 else ("Medium" if score >= 4 else "Low")
    return score, label, priority

@app.get("/")
def root():
    return {"service": "Shiv Stone Leads Search API", "status": "ok"}

@app.get("/health")
def health():
    return {"status": "ok", "search_configured": bool(GOOGLE_API_KEY and GOOGLE_CX)}

@app.post("/api/search")
async def search(req: SearchRequest):
    if not GOOGLE_API_KEY or not GOOGLE_CX:
        raise HTTPException(503, "Search provider is not configured. Set GOOGLE_CSE_API_KEY and GOOGLE_CSE_CX on the server.")
    geo = f' "{req.country}"' if req.country else ""
    queries = [
        f'"{req.product}" {req.buyer_type}{geo} contact',
        f'{req.buyer_type} {req.product} wholesale{geo}',
        f'{req.buyer_type} natural agate gemstone supplier{geo}',
    ]
    results, seen = [], set()
    async with httpx.AsyncClient(timeout=20, follow_redirects=True) as client:
        for query in queries:
            if len(results) >= req.limit:
                break
            try:
                response = await client.get(
                    "https://www.googleapis.com/customsearch/v1",
                    params={"key": GOOGLE_API_KEY, "cx": GOOGLE_CX, "q": query, "num": min(10, req.limit)}
                )
                if response.status_code != 200:
                    raise HTTPException(502, "Search provider returned an error. Check API key, search engine ID and quota.")
                payload = response.json()
            except httpx.HTTPError:
                raise HTTPException(502, "Could not reach the search provider.")
            for item in payload.get("items", []):
                url = item.get("link", "")
                domain = clean_domain(url)
                if not domain or domain in seen:
                    continue
                seen.add(domain)
                title, snippet = item.get("title", ""), item.get("snippet", "")
                score, label, priority = score_result(title, snippet)
                results.append({
                    "company": company_name(title) or domain,
                    "country": req.country or "Not confirmed",
                    "website": url, "url": url, "source_url": url,
                    "snippet": snippet[:500], "score": score,
                    "match_label": label, "priority": priority,
                    "email": "", "phone": ""
                })
                if len(results) >= req.limit:
                    break
    results.sort(key=lambda x: x["score"], reverse=True)
    return {"count": len(results), "results": results, "note": "Prospects only. Verify business relevance and public contact details manually."}
