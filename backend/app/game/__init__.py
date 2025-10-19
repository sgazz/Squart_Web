"""
Game logic package for SquartThree
"""

from .squart_logic import SquartGame, create_new_game, validate_move, make_move, get_game_result
from .squart_logic import CellType, Player, GameStatus

__all__ = [
    "SquartGame",
    "create_new_game", 
    "validate_move",
    "make_move",
    "get_game_result",
    "CellType",
    "Player", 
    "GameStatus"
]
