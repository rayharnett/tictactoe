// =========================================
// CONSTANTS & CONFIGURATION
// =========================================

const API_BASE_URL = 'http://localhost:8000/v1';
const ANIMATION_DELAY = 300;

// =========================================
// STATE MANAGEMENT
// =========================================

let currentGameId = null;
let isPlayerTurn = true;
let isGameActive = false;

// =========================================
// DOM ELEMENTS
// =========================================

const elements = {
    board: document.getElementById('board'),
    status: document.getElementById('status'),
    newGameBtn: document.getElementById('new-game-btn'),
    historyBtn: document.getElementById('history-btn'),
    historyModal: document.getElementById('history-modal'),
    closeModal: document.getElementById('close-modal'),
    historyList: document.getElementById('history-list'),
    cells: document.querySelectorAll('.cell')
};

// =========================================
// INITIALIZATION
// =========================================

document.addEventListener('DOMContentLoaded', () => {
    initializeEventListeners();
});

function initializeEventListeners() {
    elements.newGameBtn.addEventListener('click', handleNewGame);
    elements.historyBtn.addEventListener('click', handleShowHistory);
    elements.closeModal.addEventListener('click', handleCloseModal);
    elements.historyModal.addEventListener('click', (e) => {
        if (e.target === elements.historyModal) {
            handleCloseModal();
        }
    });

    elements.cells.forEach(cell => {
        cell.addEventListener('click', handleCellClick);
    });
}

// =========================================
// GAME LOGIC
// =========================================

async function handleNewGame() {
    try {
        updateStatus('Creating new game...', '🎮', 'player-turn');
        disableBoard();

        const response = await fetch(`${API_BASE_URL}/games`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (!response.ok) {
            throw new Error('Failed to create game');
        }

        const data = await response.json();
        currentGameId = data.game_id;
        isGameActive = true;
        isPlayerTurn = true;

        clearBoard();
        renderBoard(data.board);
        updateStatus("Your turn! Place your X", '🎯', 'player-turn');
        enableBoard();

    } catch (error) {
        console.error('Error creating game:', error);
        updateStatus('Error creating game. Please try again.', '❌', 'game-lost');
    }
}

async function handleCellClick(event) {
    if (!isGameActive || !isPlayerTurn) {
        return;
    }

    const cell = event.target;

    // Check if cell is already occupied
    if (cell.classList.contains('x') || cell.classList.contains('o')) {
        return;
    }

    const row = parseInt(cell.dataset.row);
    const col = parseInt(cell.dataset.col);

    try {
        isPlayerTurn = false;
        disableBoard();
        updateStatus('Sending your move...', '⏳', 'computer-turn');

        const response = await fetch(`${API_BASE_URL}/games/${currentGameId}/moves?x=${col}&y=${row}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Invalid move');
        }

        const data = await response.json();

        // Render the board after player's move
        renderBoard(data.board);

        // Check game state
        if (data.state === 'player_won') {
            handleGameEnd('You won! 🎉', 'game-won');
            highlightWinningCells(data.board, 'X');
        } else if (data.state === 'draw') {
            handleGameEnd("It's a draw!", 'game-draw');
        } else if (data.state === 'computer_won') {
            handleGameEnd('Computer won!', 'game-lost');
            highlightWinningCells(data.board, 'O');
        } else {
            // Game continues
            updateStatus("Your turn! Place your X", '🎯', 'player-turn');
            isPlayerTurn = true;
            enableBoard();
        }

    } catch (error) {
        console.error('Error making move:', error);
        updateStatus(`Error: ${error.message}`, '❌', 'game-lost');
        isPlayerTurn = true;
        enableBoard();
    }
}

function handleGameEnd(message, statusClass) {
    isGameActive = false;
    isPlayerTurn = false;
    disableBoard();

    let icon = '🏁';
    if (statusClass === 'game-won') {
        icon = '🏆';
    } else if (statusClass === 'game-lost') {
        icon = '😔';
    } else if (statusClass === 'game-draw') {
        icon = '🤝';
    }

    updateStatus(message, icon, statusClass);
}

// =========================================
// BOARD RENDERING
// =========================================

function renderBoard(board) {
    elements.cells.forEach(cell => {
        const row = parseInt(cell.dataset.row);
        const col = parseInt(cell.dataset.col);
        const value = board[row][col];

        // Remove previous classes
        cell.classList.remove('x', 'o');

        // Add new content
        if (value === 'X') {
            cell.textContent = 'X';
            cell.classList.add('x');
        } else if (value === 'O') {
            cell.textContent = 'O';
            cell.classList.add('o');
        } else {
            cell.textContent = '';
        }
    });
}

function clearBoard() {
    elements.cells.forEach(cell => {
        cell.textContent = '';
        cell.classList.remove('x', 'o', 'winner', 'disabled');
    });
}

function disableBoard() {
    elements.cells.forEach(cell => {
        cell.classList.add('disabled');
    });
}

function enableBoard() {
    elements.cells.forEach(cell => {
        if (!cell.classList.contains('x') && !cell.classList.contains('o')) {
            cell.classList.remove('disabled');
        }
    });
}

function highlightWinningCells(board, player) {
    const winningPositions = findWinningPositions(board, player);

    if (winningPositions.length > 0) {
        winningPositions.forEach(([row, col]) => {
            const cell = document.querySelector(`.cell[data-row="${row}"][data-col="${col}"]`);
            if (cell) {
                cell.classList.add('winner');
            }
        });
    }
}

function findWinningPositions(board, player) {
    // Check rows
    for (let row = 0; row < 3; row++) {
        if (board[row][0] === player && board[row][1] === player && board[row][2] === player) {
            return [[row, 0], [row, 1], [row, 2]];
        }
    }

    // Check columns
    for (let col = 0; col < 3; col++) {
        if (board[0][col] === player && board[1][col] === player && board[2][col] === player) {
            return [[0, col], [1, col], [2, col]];
        }
    }

    // Check diagonals
    if (board[0][0] === player && board[1][1] === player && board[2][2] === player) {
        return [[0, 0], [1, 1], [2, 2]];
    }

    if (board[0][2] === player && board[1][1] === player && board[2][0] === player) {
        return [[0, 2], [1, 1], [2, 0]];
    }

    return [];
}

// =========================================
// UI UPDATES
// =========================================

function updateStatus(message, icon, className) {
    const statusIcon = elements.status.querySelector('.status-icon');
    const statusText = elements.status.querySelector('.status-text');

    // Remove all status classes
    elements.status.classList.remove('player-turn', 'computer-turn', 'game-won', 'game-lost', 'game-draw');

    // Add new class
    if (className) {
        elements.status.classList.add(className);
    }

    // Update content
    statusIcon.textContent = icon;
    statusText.textContent = message;
}

// =========================================
// HISTORY MODAL
// =========================================

async function handleShowHistory() {
    try {
        const response = await fetch(`${API_BASE_URL}/games`);

        if (!response.ok) {
            throw new Error('Failed to fetch game history');
        }

        const data = await response.json();
        renderHistory(data.games);
        elements.historyModal.classList.add('active');

    } catch (error) {
        console.error('Error fetching history:', error);
        updateStatus('Error loading history', '❌', 'game-lost');
    }
}

function handleCloseModal() {
    elements.historyModal.classList.remove('active');
}

function renderHistory(games) {
    if (games.length === 0) {
        elements.historyList.innerHTML = `
            <div class="empty-state">
                <div class="empty-state-icon">🎮</div>
                <p>No games played yet.<br>Start a new game to begin!</p>
            </div>
        `;
        return;
    }

    // Sort games by creation date (newest first)
    const sortedGames = [...games].sort((a, b) =>
        new Date(b.created_at) - new Date(a.created_at)
    );

    elements.historyList.innerHTML = sortedGames.map(game => {
        const statusClass = getStatusClass(game.state);
        const statusText = getStatusText(game.state);
        const date = formatDate(game.created_at);

        return `
            <div class="history-item">
                <div class="history-header">
                    <span class="history-status ${statusClass}">${statusText}</span>
                    <span class="history-date">${date}</span>
                </div>
                <div class="history-board">
                    ${renderHistoryBoard(game.board)}
                </div>
            </div>
        `;
    }).join('');
}

function renderHistoryBoard(board) {
    return board.flat().map(cell => {
        let className = 'history-cell';
        let content = '';

        if (cell === 'X') {
            className += ' x';
            content = 'X';
        } else if (cell === 'O') {
            className += ' o';
            content = 'O';
        }

        return `<div class="${className}">${content}</div>`;
    }).join('');
}

function getStatusClass(state) {
    switch (state) {
        case 'player_won':
            return 'won';
        case 'computer_won':
            return 'lost';
        case 'draw':
            return 'draw';
        case 'in_progress':
            return 'in-progress';
        default:
            return '';
    }
}

function getStatusText(state) {
    switch (state) {
        case 'player_won':
            return '🏆 You Won';
        case 'computer_won':
            return '💻 Computer Won';
        case 'draw':
            return '🤝 Draw';
        case 'in_progress':
            return '⏳ In Progress';
        default:
            return state;
    }
}

function formatDate(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diffMs = now - date;
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMs / 3600000);
    const diffDays = Math.floor(diffMs / 86400000);

    if (diffMins < 1) {
        return 'Just now';
    } else if (diffMins < 60) {
        return `${diffMins} min${diffMins > 1 ? 's' : ''} ago`;
    } else if (diffHours < 24) {
        return `${diffHours} hour${diffHours > 1 ? 's' : ''} ago`;
    } else if (diffDays < 7) {
        return `${diffDays} day${diffDays > 1 ? 's' : ''} ago`;
    } else {
        return date.toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric',
            year: 'numeric'
        });
    }
}
