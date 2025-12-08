import feedparser
import hashlib
from datetime import datetime
from .models import Article

def fetch_feed(name: str, url: str):
    feed = feedparser.parse(url)
    articles = []

    for entry in feed.entries:
        # generate deterministic ID
        uid = hashlib.md5(entry.link.encode("utf-8")).hexdigest()

        published = None
        if "published" in entry:
            try:
                published = datetime(*entry.published_parsed[:6])
            except:
                pass

        articles.append(Article(
            id=uid,
            source=name,
            title=entry.title,
            url=entry.link,
            published=published,
        ))

    return articles
