from .feeds import RSS_FEEDS
from .fetch import fetch_feed

def get_all_articles():
    all_articles = []
    for name, url in RSS_FEEDS.items():
        articles = fetch_feed(name, url)
        print(f"Fetched {len(articles)} articles from {name}...")
        all_articles.extend(articles)

    return all_articles

if __name__ == "__main__":
    articles = get_all_articles()
    print(f"Fetched {len(articles)} articles")

    for art in articles[:5]:
        print(art)
