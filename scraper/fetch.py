import feedparser
import hashlib
from datetime import datetime
from scraper.models import Article

REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
    ),
    "Accept-Language": "en-US,en;q=0.9,fr;q=0.8",
}

def fetch_feed(name: str, url: str):
    feed = feedparser.parse(url, request_headers=REQUEST_HEADERS)
    
    if not feed.entries:
        print(f"[WARN] {name} returned 0 entries")
        return []

    articles = []
    for entry in feed.entries:
        uid = hashlib.md5(entry.link.encode("utf-8")).hexdigest()

        published = None
        if hasattr(entry, "published_parsed") and entry.published_parsed:
            published = datetime(*entry.published_parsed[:6])

        articles.append(Article(
            id=uid,
            source=name,
            title=entry.title,
            url=entry.link,
            published=published,
        ))

    print(f"Fetched {len(articles)} articles from {name}")
    return articles
