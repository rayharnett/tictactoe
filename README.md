# Tic-Tac-Toe REST API

A simple REST API for playing tic-tac-toe against a computer opponent, built with FastAPI and Python. Features a clean web interface for interactive gameplay.

## Features

- **REST API** with versioned endpoints (`/v1/games`)
- **Automatic computer opponent** that responds to player moves
- **Persistent game storage** using JSON file storage
- **Move history tracking** for game replay and analysis
- **Interactive web interface** with modern, responsive design
- **CORS enabled** for easy frontend integration

## Tech Stack

- **Backend**: FastAPI 0.109.0, Python 3.x
- **Server**: Uvicorn 0.27.0
- **Testing**: pytest, httpx
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Storage**: JSON file persistence

## How to Run

### Prerequisites

- Python 3.14 or higher
- pip (Python package manager)

### Installation & Setup

1. **Clone or download the project**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the API server**:
   
   **Option A: Using VS Code (recommended)**
   
   If you're using VS Code or a compatible IDE, you can use the included launch configurations:
   - Press `F5` or go to Run → Start Debugging
   - Select **"Launch Full Game (API + Web)"** to start both the API server and web server
   - Or select individual configurations:
     - **"FASTMCP: Backend API"** - Starts the FastAPI server on port 8000
     - **"Web Server: index.html"** - Starts a web server on port 3001
   
   **Option B: Manual command line**
   ```bash
   uvicorn main:app --reload
   ```

   The API will be available at `http://localhost:8000`

5. **Open the web interface**:
   - If using VS Code launch config: Visit `http://localhost:3001`
   - If using manual setup: Open `index.html` directly in your web browser

### Running Tests

```bash
pytest tests/
```

Or use the test runner:
```bash
python run_tests.py
```

## API Documentation

Once the server is running, visit:
- **Interactive API docs**: http://localhost:8000/docs
- **Alternative docs**: http://localhost:8000/redoc

### Key Endpoints

- `POST /v1/games` - Create a new game
- `POST /v1/games/{game_id}/moves?x={x}&y={y}` - Make a move
- `GET /v1/games/{game_id}/moves` - Get move history
- `GET /v1/games` - List all games

## Development Time

**Total time spent**: Approximately 2 hours

This includes:
- API design and implementation
- Game logic and computer opponent
- JSON persistence layer
- Web interface development
- Testing and validation

## Assumptions Made

1. **Single player mode only**: The API assumes one human player (X) vs. computer (O)
2. **Random computer moves**: The computer opponent makes random valid moves (no AI strategy)
3. **Local storage**: Games are persisted to a local JSON file (`games.json`)
4. **No authentication**: The API is open and doesn't require user authentication
5. **Player always goes first**: The human player (X) always makes the first move
6. **Coordinate system**: Uses 0-indexed coordinates (0-2) for both x and y axes

## Trade-offs Made

1. **Simplicity over sophistication**: 
   - Used random computer moves instead of implementing minimax or other AI algorithms
   - Kept the codebase minimal and easy to understand

2. **JSON file storage vs. database**:
   - Chose JSON for simplicity and zero configuration
   - Trade-off: Not suitable for high-concurrency scenarios
   - Benefit: Easy to inspect, debug, and requires no database setup

3. **In-memory + file persistence**:
   - Games loaded into memory on startup for fast access
   - Saved to disk after each operation
   - Trade-off: Memory usage grows with game count
   - Benefit: Fast read operations during gameplay

4. **Minimal error handling**:
   - Focused on core validation (occupied cells, invalid coordinates, finished games)
   - Trade-off: Less defensive against edge cases
   - Benefit: Cleaner, more readable code

5. **No game expiration**:
   - All games persist indefinitely
   - Trade-off: Storage grows over time
   - Benefit: Complete game history available

## Special Features

### Interactive Web Interface

The project includes a polished HTML/CSS/JavaScript frontend with:

- **Modern, responsive design** that works on desktop and mobile
- **Visual feedback** for moves and game states
- **Real-time updates** showing both player and computer moves
- **Game history modal** to review past games
- **Smooth animations** and hover effects
- **Clean typography** using Inter font family
- **Intuitive controls** for starting new games and viewing history

The interface provides a much better user experience than raw API calls, making it easy to test and demonstrate the API functionality.

### Additional Technical Features

- **API versioning** (`/v1/` prefix) for future compatibility
- **Comprehensive test suite** covering game logic, storage, and API endpoints
- **Move history tracking** with timestamps and board states after each move
- **CORS middleware** configured for easy frontend integration
- **Structured project layout** with separate modules for logic, storage, and API
- **VS Code launch configurations** for one-click debugging and development

## Project Structure

```
.
├── main.py              # FastAPI application and endpoints
├── game_logic.py        # Core game logic (winner detection, computer moves)
├── storage.py           # JSON persistence layer
├── games.json           # Persistent game storage (created on first run)
├── index.html           # Web interface
├── script.js            # Frontend JavaScript
├── styles.css           # Frontend styling
├── requirements.txt     # Python dependencies
├── run_tests.py         # Test runner
└── tests/               # Test suite
    ├── test_game_logic.py
    ├── test_storage.py
    └── test_main.py
```

## What's Next?

Potential enhancements for future iterations:

- Implement smarter computer AI (minimax algorithm)
- Add multiplayer support (human vs. human)
- Add game expiration/cleanup for old games
- Implement user accounts and authentication
- Add game statistics and leaderboards
- Support different board sizes (4x4, 5x5)
- Add WebSocket support for real-time updates

## License

This project was created as a coding challenge demonstration.
