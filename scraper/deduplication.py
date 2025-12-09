import json
from pathlib import Path

SEEN_PATH = Path("storage/seen.json")

def load_seen():
    if not SEEN_PATH.exists():
        return set()
    with open(SEEN_PATH, "r") as f:
        return set(json.load(f))

def save_seen(seen_ids):
    with open(SEEN_PATH, "w") as f:
        json.dump(list(seen_ids), f)
