import pytest
import os
import json
from storage import load_games, save_games, GAMES_FILE

# We will patch GAMES_FILE for testing purposes. 
# Since GAMES_FILE is a module-level variable in storage.py, 
# we need to ensure we are modifying the one used by the functions.
# However, modifying a global imported variable can be tricky.
# A cleaner way is to use mock.patch but for simplicity and since the user 
# asked for simple tests, we can just temporarily rename the real file if it exists
# or rely on a setup/teardown fixture that sets a test filename.
#
# But `storage.py` hardcodes `GAMES_FILE = "games.json"`.
# To test properly without affecting production data, checking if `games.json` exists
# and backing it up is a good idea, OR we can mock `os.path.exists`, `open`, etc.

# Let's try mocking `storage.GAMES_FILE` if possible, but python imports might have bound it already.
# Actually, since we import `GAMES_FILE` in the test file, changing it here won't affect `storage.py`.
# We need to monkeypatch `storage.GAMES_FILE`.

@pytest.fixture
def mock_games_file(monkeypatch, tmp_path):
    # Create a temporary file path
    p = tmp_path / "test_games.json"
    # Monkeypatch the variable in the storage module
    monkeypatch.setattr("storage.GAMES_FILE", str(p))
    return p

def test_load_games_empty(mock_games_file):
    # File doesn't exist yet
    games = load_games()
    assert games == {}

def test_save_and_load_games(mock_games_file):
    test_data = {
        "game1": {"id": "game1", "data": "foo"},
        "game2": {"id": "game2", "data": "bar"}
    }
    
    save_games(test_data)
    
    assert os.path.exists(str(mock_games_file))
    
    loaded_games = load_games()
    assert loaded_games == test_data

def test_load_games_corrupt(mock_games_file):
    # Create a file with invalid JSON
    with open(str(mock_games_file), 'w') as f:
        f.write("{invalid_json")
        
    games = load_games()
    assert games == {}

def test_save_games_atomic(mock_games_file):
    # Verify that saving creates the file
    test_data = {"id": "123"}
    save_games(test_data)
    
    with open(str(mock_games_file), 'r') as f:
        content = json.load(f)
    
    assert content == test_data