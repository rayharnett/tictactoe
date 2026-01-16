import pytest
from game_logic import check_winner, is_draw, get_empty_cells, make_computer_move

def test_check_winner_rows():
    board_x = [
        ["X", "X", "X"],
        [".", ".", "."],
        [".", ".", "."]
    ]
    assert check_winner(board_x) == "X"

    board_o = [
        [".", ".", "."],
        ["O", "O", "O"],
        [".", ".", "."]
    ]
    assert check_winner(board_o) == "O"

def test_check_winner_columns():
    board = [
        ["X", ".", "."],
        ["X", ".", "."],
        ["X", ".", "."]
    ]
    assert check_winner(board) == "X"

def test_check_winner_diagonals():
    board_diag1 = [
        ["O", ".", "."],
        [".", "O", "."],
        [".", ".", "O"]
    ]
    assert check_winner(board_diag1) == "O"

    board_diag2 = [
        [".", ".", "X"],
        [".", "X", "."],
        ["X", ".", "."]
    ]
    assert check_winner(board_diag2) == "X"

def test_check_winner_none():
    board = [
        ["X", "O", "X"],
        ["O", "X", "O"],
        ["O", "X", "O"]
    ]
    # In this specific filled board, it's a draw, so winner is None
    assert check_winner(board) is None
    
    empty_board = [
        [".", ".", "."],
        [".", ".", "."],
        [".", ".", "."]
    ]
    assert check_winner(empty_board) is None

def test_is_draw():
    draw_board = [
        ["X", "O", "X"],
        ["O", "X", "O"],
        ["O", "X", "O"]
    ]
    assert is_draw(draw_board) is True

    not_draw_board = [
        ["X", "O", "."],
        ["O", "X", "O"],
        ["O", "X", "O"]
    ]
    assert is_draw(not_draw_board) is False
    
    winner_board = [
        ["X", "X", "X"],
        [".", ".", "."],
        [".", ".", "."]
    ]
    # Even if not full, if there is a winner, it's not a draw (logic in is_draw checks winner first)
    assert is_draw(winner_board) is False

def test_get_empty_cells():
    board = [
        ["X", ".", "X"],
        [".", "O", "."],
        ["O", "X", "O"]
    ]
    empty = get_empty_cells(board)
    assert len(empty) == 3
    assert (1, 0) in empty
    assert (0, 1) in empty
    assert (2, 1) in empty

def test_make_computer_move():
    board = [
        ["X", ".", "X"],
        [".", "O", "."],
        ["O", "X", "O"]
    ]
    # Possible empty cells: (1, 0), (0, 1), (2, 1)
    move = make_computer_move(board)
    assert move in [(1, 0), (0, 1), (2, 1)]