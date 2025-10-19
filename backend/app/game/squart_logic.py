"""
Squart Game Logic Implementation
Core game rules and mechanics for Squart 3D
"""

from typing import List, Tuple, Optional, Dict, Any
from enum import Enum
import random
import copy


class CellType(Enum):
    """Types of cells on the game board"""
    EMPTY = "empty"
    BLOCKED = "blocked"
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"


class Player(Enum):
    """Player types"""
    PLAYER1 = "player1"  # Blue - Horizontal tokens
    PLAYER2 = "player2"  # Red - Vertical tokens


class GameStatus(Enum):
    """Game status states"""
    ACTIVE = "active"
    FINISHED = "finished"
    ABANDONED = "abandoned"


class SquartGame:
    """Main game logic class for Squart"""
    
    def __init__(self, board_size: int = 7):
        self.board_size = board_size
        self.board = self._create_empty_board()
        self.current_player = Player.PLAYER1
        self.status = GameStatus.ACTIVE
        self.move_count = 0
        self.winner = None
        self.last_move = None
        
        # Add blocked cells (17-19% of board)
        self._add_blocked_cells()
    
    def _create_empty_board(self) -> List[List[CellType]]:
        """Create an empty board"""
        return [[CellType.EMPTY for _ in range(self.board_size)] 
                for _ in range(self.board_size)]
    
    def _add_blocked_cells(self):
        """Add blocked cells randomly (17-19% of board)"""
        total_cells = self.board_size * self.board_size
        blocked_percentage = random.uniform(0.17, 0.19)
        num_blocked = int(total_cells * blocked_percentage)
        
        # Get all possible positions
        positions = [(i, j) for i in range(self.board_size) 
                    for j in range(self.board_size)]
        
        # Randomly select positions to block
        blocked_positions = random.sample(positions, num_blocked)
        
        for x, y in blocked_positions:
            self.board[y][x] = CellType.BLOCKED
    
    def is_valid_move(self, x: int, y: int, orientation: str) -> bool:
        """Check if a move is valid"""
        if self.status != GameStatus.ACTIVE:
            return False
        
        if not (0 <= x < self.board_size and 0 <= y < self.board_size):
            return False
        
        if self.board[y][x] != CellType.EMPTY:
            return False
        
        if orientation == "horizontal":
            # Check if horizontal placement is valid
            if x + 1 >= self.board_size:
                return False
            if self.board[y][x + 1] != CellType.EMPTY:
                return False
        elif orientation == "vertical":
            # Check if vertical placement is valid
            if y + 1 >= self.board_size:
                return False
            if self.board[y + 1][x] != CellType.EMPTY:
                return False
        else:
            return False
        
        return True
    
    def make_move(self, x: int, y: int, orientation: str) -> bool:
        """Make a move on the board"""
        if not self.is_valid_move(x, y, orientation):
            return False
        
        # Place the token
        if orientation == "horizontal":
            self.board[y][x] = CellType.HORIZONTAL
            self.board[y][x + 1] = CellType.HORIZONTAL
        else:  # vertical
            self.board[y][x] = CellType.VERTICAL
            self.board[y + 1][x] = CellType.VERTICAL
        
        # Update game state
        self.move_count += 1
        self.last_move = {
            "x": x,
            "y": y,
            "orientation": orientation,
            "player": self.current_player.value
        }
        
        # Check for win condition
        if self._check_win_condition():
            self.status = GameStatus.FINISHED
            self.winner = self.current_player
        else:
            # Switch players
            self.current_player = (Player.PLAYER2 if self.current_player == Player.PLAYER1 
                                 else Player.PLAYER1)
        
        return True
    
    def _check_win_condition(self) -> bool:
        """Check if current player has won (opponent has no valid moves)"""
        # Check if opponent has any valid moves
        opponent = Player.PLAYER2 if self.current_player == Player.PLAYER1 else Player.PLAYER1
        
        # Check all possible moves for opponent
        for y in range(self.board_size):
            for x in range(self.board_size):
                if self.board[y][x] == CellType.EMPTY:
                    # Check horizontal move
                    if self._is_valid_move_for_player(x, y, "horizontal", opponent):
                        return False
                    # Check vertical move
                    if self._is_valid_move_for_player(x, y, "vertical", opponent):
                        return False
        
        return True
    
    def _is_valid_move_for_player(self, x: int, y: int, orientation: str, player: Player) -> bool:
        """Check if a move is valid for a specific player"""
        if not (0 <= x < self.board_size and 0 <= y < self.board_size):
            return False
        
        if self.board[y][x] != CellType.EMPTY:
            return False
        
        if orientation == "horizontal":
            if x + 1 >= self.board_size:
                return False
            if self.board[y][x + 1] != CellType.EMPTY:
                return False
        elif orientation == "vertical":
            if y + 1 >= self.board_size:
                return False
            if self.board[y + 1][x] != CellType.EMPTY:
                return False
        else:
            return False
        
        return True
    
    def get_valid_moves(self, player: Player) -> List[Dict[str, Any]]:
        """Get all valid moves for a player"""
        valid_moves = []
        
        for y in range(self.board_size):
            for x in range(self.board_size):
                if self.board[y][x] == CellType.EMPTY:
                    # Check horizontal move
                    if self._is_valid_move_for_player(x, y, "horizontal", player):
                        valid_moves.append({
                            "x": x,
                            "y": y,
                            "orientation": "horizontal"
                        })
                    # Check vertical move
                    if self._is_valid_move_for_player(x, y, "vertical", player):
                        valid_moves.append({
                            "x": x,
                            "y": y,
                            "orientation": "vertical"
                        })
        
        return valid_moves
    
    def get_game_state(self) -> Dict[str, Any]:
        """Get current game state"""
        return {
            "board": [[cell.value for cell in row] for row in self.board],
            "current_player": self.current_player.value,
            "status": self.status.value,
            "move_count": self.move_count,
            "winner": self.winner.value if self.winner else None,
            "last_move": self.last_move,
            "board_size": self.board_size
        }
    
    def get_board_for_display(self) -> List[List[str]]:
        """Get board representation for display"""
        display_board = []
        for row in self.board:
            display_row = []
            for cell in row:
                if cell == CellType.EMPTY:
                    display_row.append(".")
                elif cell == CellType.BLOCKED:
                    display_row.append("X")
                elif cell == CellType.HORIZONTAL:
                    display_row.append("H")
                elif cell == CellType.VERTICAL:
                    display_row.append("V")
            display_board.append(display_row)
        return display_board
    
    def print_board(self):
        """Print the current board state"""
        print(f"\nCurrent player: {self.current_player.value}")
        print(f"Move count: {self.move_count}")
        print(f"Status: {self.status.value}")
        if self.winner:
            print(f"Winner: {self.winner.value}")
        
        print("\nBoard:")
        for i, row in enumerate(self.get_board_for_display()):
            print(f"{i:2d}: {' '.join(row)}")
        print("   " + " ".join([str(i) for i in range(self.board_size)]))
    
    def copy(self):
        """Create a deep copy of the game state"""
        new_game = SquartGame(self.board_size)
        new_game.board = copy.deepcopy(self.board)
        new_game.current_player = self.current_player
        new_game.status = self.status
        new_game.move_count = self.move_count
        new_game.winner = self.winner
        new_game.last_move = copy.deepcopy(self.last_move)
        return new_game


def create_new_game(board_size: int = 7) -> SquartGame:
    """Create a new Squart game"""
    return SquartGame(board_size)


def validate_move(game: SquartGame, x: int, y: int, orientation: str) -> bool:
    """Validate a move for a game"""
    return game.is_valid_move(x, y, orientation)


def make_move(game: SquartGame, x: int, y: int, orientation: str) -> bool:
    """Make a move in a game"""
    return game.make_move(x, y, orientation)


def get_game_result(game: SquartGame) -> Optional[Player]:
    """Get the winner of a finished game"""
    return game.winner if game.status == GameStatus.FINISHED else None
