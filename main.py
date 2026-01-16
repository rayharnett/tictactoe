import uuid
from datetime import datetime, timezone
from typing import Dict

from fastapi import FastAPI, HTTPException, APIRouter
from fastapi.middleware.cors import CORSMiddleware

from storage import load_games, save_games
from game_logic import check_winner, is_draw, get_empty_cells, make_computer_move

app = FastAPI(title="Tic-Tac-Toe API")
router_v1 = APIRouter(prefix="/v1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global in-memory storage
games: Dict[str, dict] = {}


@app.on_event("startup")
def startup_event():
    """Load games from JSON file on app startup."""
    global games
    games = load_games()


@app.get("/")
def root():
    return {"message": "Tic-Tac-Toe API"}


@router_v1.post("/games", status_code=201)
def create_game():
    """
    Create a new tic-tac-toe game.
    
    Returns:
        - game_id: Unique identifier for the game
        - board: 3x3 board initialized with all "." cells
        - state: Game state set to "in_progress"
    """
    game_id = str(uuid.uuid4())
    board = [[".", ".", "."], [".", ".", "."], [".", ".", "."]]
    state = "in_progress"
    created_at = datetime.now(timezone.utc).isoformat()
    
    game = {
        "id": game_id,
        "board": board,
        "state": state,
        "created_at": created_at,
        "moves": []
    }
    
    games[game_id] = game
    save_games(games)
    
    return {
        "game_id": game_id,
        "board": board,
        "state": state
    }


@router_v1.post("/games/{game_id}/moves")
def make_move(game_id: str, x: int, y: int):
    """
    Make a player move and trigger computer response.
    """
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    
    if game["state"] != "in_progress":
        raise HTTPException(status_code=409, detail="Game is already finished")
    
    if not (0 <= x <= 2 and 0 <= y <= 2):
        raise HTTPException(status_code=400, detail="Coordinates must be in range 0-2")
    
    if game["board"][y][x] != ".":
        raise HTTPException(status_code=400, detail="Cell is already occupied")
    
    # Process player move
    game["board"][y][x] = "X"
    
    player_move_record = {
        "player": "X",
        "x": x,
        "y": y,
        "board_after": [row[:] for row in game["board"]],
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    game["moves"].append(player_move_record)
    
    # Check game state after player move
    winner = check_winner(game["board"])
    if winner == "X":
        game["state"] = "player_won"
    elif is_draw(game["board"]):
        game["state"] = "draw"
    
    response = {
        "board": game["board"],
        "state": game["state"],
        "player_move": {"x": x, "y": y}
    }
    
    # Process computer move if game still in progress
    if game["state"] == "in_progress":
        empty_cells = get_empty_cells(game["board"])
        if empty_cells:
            computer_move_coords = make_computer_move(game["board"])
            game["board"][computer_move_coords[1]][computer_move_coords[0]] = "O"
            
            computer_move_record = {
                "player": "O",
                "x": computer_move_coords[0],
                "y": computer_move_coords[1],
                "board_after": [row[:] for row in game["board"]],
                "timestamp": datetime.now(timezone.utc).isoformat()
            }
            game["moves"].append(computer_move_record)
            
            winner = check_winner(game["board"])
            if winner == "O":
                game["state"] = "computer_won"
            elif is_draw(game["board"]):
                game["state"] = "draw"
            
            response["board"] = game["board"]
            response["state"] = game["state"]
            response["computer_move"] = {"x": computer_move_coords[0], "y": computer_move_coords[1]}
    
    save_games(games)
    return response


@router_v1.get("/games/{game_id}/moves")
def get_move_history(game_id: str):
    """Retrieve chronological move history for a game."""
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    return {"moves": games[game_id]["moves"]}


@router_v1.get("/games")
def get_all_games():
    """Retrieve all games in chronological order."""
    games_list = sorted(games.values(), key=lambda g: g["created_at"])
    
    return {
        "games": [
            {
                "game_id": game["id"],
                "state": game["state"],
                "board": game["board"],
                "created_at": game["created_at"]
            }
            for game in games_list
        ]
    }

app.include_router(router_v1)
