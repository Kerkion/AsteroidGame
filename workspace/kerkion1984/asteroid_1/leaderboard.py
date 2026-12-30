import json
from pathlib import Path
from constants import MAX_ENTRIES

LEADERBOARD_FILE = Path("leaderboard.json")



def load_leaderboard() -> list[dict]:
    if not LEADERBOARD_FILE.exists():
        return []
    try:
        data = json.loads(LEADERBOARD_FILE.read_text(encoding="utf-8"))
        return sorted(data, key=lambda entry: entry["score"], reverse=True)[:MAX_ENTRIES]
    except (json.JSONDecodeError, KeyError, TypeError):
        return []


def add_score(name: str, score: int) -> list[dict]:
    entries = load_leaderboard()
    clean_name = (name.strip() or "AAA")[:10].upper()
    entries.append({"name": clean_name, "score": score})
    entries = sorted(entries, key=lambda entry: entry["score"], reverse=True)[:MAX_ENTRIES]
    LEADERBOARD_FILE.write_text(json.dumps(entries, indent=2), encoding="utf-8")
    return entries
