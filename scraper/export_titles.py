import csv
from scraper.main import get_all_articles

OUTPUT = "data/titles_raw.csv"

def export_titles():
    articles = get_all_articles()

    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "source", "title", "url", "published"])

        for a in articles:
            writer.writerow([a.id, a.source, a.title, a.url, a.published])

    print(f"Exported {len(articles)}, titles: {OUTPUT}")

if __name__ == "__main__":
    export_titles()
