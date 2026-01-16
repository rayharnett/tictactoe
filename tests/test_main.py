import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from main import app

# We need to mock load_games and save_games to avoid disk I/O during tests
# and to avoid messing with the real games.json.

@pytest.fixture
def client():
    # Patch load_games and save_games in 'main' module
    with patch("main.load_games", return_value={}), \
         patch("main.save_games"):
        
        # We also need to clear the global games dict in main to ensure isolation
        import main
        main.games = {}
        
        with TestClient(app) as c:
            yield c

def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Tic-Tac-Toe API"}

def test_create_game(client):
    response = client.post("/v1/games")
    assert response.status_code == 201
    data = response.json()
    assert "game_id" in data
    assert "board" in data
    assert data["state"] == "in_progress"
    
    # Verify board is empty
    assert data["board"] == [[".", ".", "."], [".", ".", "."], [".", ".", "."]]

def test_make_move(client):
    # 1. Create a game
    create_resp = client.post("/v1/games")
    game_id = create_resp.json()["game_id"]
    
    # 2. Make a move
    move_resp = client.post(f"/v1/games/{game_id}/moves", params={"x": 1, "y": 1})
    assert move_resp.status_code == 200
    data = move_resp.json()
    
    assert data["player_move"] == {"x": 1, "y": 1}
    # Center should be X
    assert data["board"][1][1] == "X"
    # Computer should have moved too (unless game somehow ended or no spots, but board was empty)
    assert "computer_move" in data
    
    # Verify state is still valid
    assert data["state"] in ["in_progress", "player_won", "computer_won", "draw"]

def test_make_move_invalid_coords(client):
    create_resp = client.post("/v1/games")
    game_id = create_resp.json()["game_id"]
    
    response = client.post(f"/v1/games/{game_id}/moves", params={"x": 5, "y": 5})
    assert response.status_code == 400

def test_make_move_occupied_cell(client):
    create_resp = client.post("/v1/games")
    game_id = create_resp.json()["game_id"]
    
    # First move to (0,0)
    client.post(f"/v1/games/{game_id}/moves", params={"x": 0, "y": 0})
    
    # Try to move to (0,0) again
    response = client.post(f"/v1/games/{game_id}/moves", params={"x": 0, "y": 0})
    assert response.status_code == 400
    assert "occupied" in response.json()["detail"].lower()

def test_get_game_history(client):
    # 1. Create Game
    create_resp = client.post("/v1/games")
    game_id = create_resp.json()["game_id"]
    
    # 2. Make a move
    client.post(f"/v1/games/{game_id}/moves", params={"x": 0, "y": 0})
    
    # 3. Get history
    history_resp = client.get(f"/v1/games/{game_id}/moves")
    assert history_resp.status_code == 200
    moves = history_resp.json()["moves"]
    
    # Should have at least player move. Computer move might also be there.
    assert len(moves) >= 1
    assert moves[0]["player"] == "X"
    assert moves[0]["x"] == 0
    assert moves[0]["y"] == 0

def test_get_all_games(client):
    # Create two games
    client.post("/v1/games")
    client.post("/v1/games")
    
    response = client.get("/v1/games")
    assert response.status_code == 200
    games_list = response.json()["games"]
    assert len(games_list) == 2