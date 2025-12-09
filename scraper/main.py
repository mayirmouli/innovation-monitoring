from scraper.feeds import RSS_FEEDS
from scraper.fetch import fetch_feed
from scraper.deduplication import load_seen, save_seen

def get_all_articles():
    all_articles = []

    for name, url in RSS_FEEDS.items():
        articles = fetch_feed(name, url)
        all_articles.extend(articles)

    return all_articles

def get_new_articles():
    seen = load_seen()
    all_articles = get_all_articles()

    new_articles = [a for a in all_articles if a.id not in seen]

    seen.update(a.id for a in new_articles)
    save_seen(seen)

    print(f"Total scraped: {len(all_articles)}")
    print(f"New articles: {len(new_articles)}")

    return new_articles

if __name__ == "__main__":
    new = get_new_articles()
    for a in new[:10]:
        print(a.title)


