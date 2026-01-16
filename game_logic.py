import random
from typing import List, Optional, Tuple


def check_winner(board: List[List[str]]) -> Optional[str]:
    """
    Check if there's a winner on the board.
    Returns "X", "O", or None.
    """
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != ".":
            return row[0]
    
    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != ".":
            return board[0][col]
    
    # Check diagonal (top-left to bottom-right)
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != ".":
        return board[0][0]
    
    # Check diagonal (top-right to bottom-left)
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != ".":
        return board[0][2]
    
    return None


def is_draw(board: List[List[str]]) -> bool:
    """
    Check if the game is a draw.
    Returns True if all cells are occupied and there's no winner.
    """
    if check_winner(board) is not None:
        return False
    
    for row in board:
        for cell in row:
            if cell == ".":
                return False
    return True


def get_empty_cells(board: List[List[str]]) -> List[Tuple[int, int]]:
    """
    Get all empty cells on the board.
    Returns a list of (x, y) tuples for cells containing ".".
    """
    empty_cells = []
    for y in range(3):
        for x in range(3):
            if board[y][x] == ".":
                empty_cells.append((x, y))
    return empty_cells


def make_computer_move(board: List[List[str]]) -> Tuple[int, int]:
    """
    Select a random empty cell for the computer's move.
    Returns (x, y) tuple of the selected cell.
    """
    empty_cells = get_empty_cells(board)
    return random.choice(empty_cells)
