import json
import os
from typing import Dict

GAMES_FILE = "games.json"


def load_games() -> Dict[str, dict]:
    """
    Load games from games.json file.
    Returns empty dict if file doesn't exist.
    Handles JSON parsing errors gracefully.
    """
    if not os.path.exists(GAMES_FILE):
        return {}
    
    try:
        with open(GAMES_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}
    except Exception:
        return {}


def save_games(games: Dict[str, dict]) -> None:
    """
    Save games dict to games.json file.
    Uses atomic writes (write to temp file, then rename) to prevent data corruption.
    """
    temp_file = f"{GAMES_FILE}.tmp"
    
    try:
        with open(temp_file, 'w') as f:
            json.dump(games, f, indent=2)
        os.replace(temp_file, GAMES_FILE)
    except Exception:
        if os.path.exists(temp_file):
            os.remove(temp_file)
        raise
