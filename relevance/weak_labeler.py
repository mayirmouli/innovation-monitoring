import pandas as pd

RELEVANT_KW = [
    "innovation", "r&d", "rd", "ai", "artificial intelligence",
    "tech", "technologie", "numérique", "digital",
    "investissement", "industrie", "start-up", "startup",
    "entreprise", "marché", "accords", "économie",
    "loi", "règlement", "finance", "partenariat"
]

IRRELEVANT_KW = [
    "football", "match", "sport", "crime", "arrestation", "accident",
    "police", "justice", "festival", "célébrité", "people"
]

INPUT = "data/titles_raw.csv"
OUTPUT = "data/titles_weak_labels.csv"

def keyword_label(title: str):
    t = title.lower()

    if any(k in t for k in RELEVANT_KW):
        return 1
    if any(k in t for k in IRRELEVANT_KW):
        return 0
    return -1  # to be manually annotated

def main():
    df = pd.read_csv(INPUT)
    df["weak_label"] = df["title"].apply(keyword_label)
    df.to_csv(OUTPUT, index=False)
    print(f"Saved weak labels to {OUTPUT}")

if __name__ == "__main__":
    main()
