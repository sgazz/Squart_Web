"""
AI algorithms for Squart game
Implements Minimax with Alpha-Beta pruning for different difficulty levels
"""

from typing import List, Dict, Any, Optional, Tuple
import random
import math
from .squart_logic import SquartGame, Player, CellType, GameStatus


class AIDifficulty:
    """AI difficulty levels"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    EXPERT = "expert"


class SquartAI:
    """AI player for Squart game"""
    
    def __init__(self, difficulty: str = AIDifficulty.MEDIUM):
        self.difficulty = difficulty
        self.max_depth = self._get_max_depth()
        self.thinking_time = self._get_thinking_time()
    
    def _get_max_depth(self) -> int:
        """Get max depth based on difficulty"""
        depth_map = {
            AIDifficulty.EASY: 2,
            AIDifficulty.MEDIUM: 4,
            AIDifficulty.HARD: 6,
            AIDifficulty.EXPERT: 8
        }
        return depth_map.get(self.difficulty, 4)
    
    def _get_thinking_time(self) -> float:
        """Get thinking time based on difficulty"""
        time_map = {
            AIDifficulty.EASY: 0.5,
            AIDifficulty.MEDIUM: 1.0,
            AIDifficulty.HARD: 2.0,
            AIDifficulty.EXPERT: 3.0
        }
        return time_map.get(self.difficulty, 1.0)
    
    def get_move(self, game: SquartGame) -> Optional[Dict[str, Any]]:
        """Get the best move for the current player"""
        if game.status != GameStatus.ACTIVE:
            return None
        
        valid_moves = game.get_valid_moves(game.current_player)
        if not valid_moves:
            return None
        
        if self.difficulty == AIDifficulty.EASY:
            return self._get_random_move(valid_moves)
        else:
            return self._get_best_move(game, valid_moves)
    
    def _get_random_move(self, valid_moves: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get a random move (Easy difficulty)"""
        return random.choice(valid_moves)
    
    def _get_best_move(self, game: SquartGame, valid_moves: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get the best move using Minimax with Alpha-Beta pruning"""
        best_move = None
        best_score = float('-inf')
        
        for move in valid_moves:
            # Create a copy of the game and make the move
            game_copy = game.copy()
            game_copy.make_move(move["x"], move["y"], move["orientation"])
            
            # Evaluate the move
            score = self._minimax(game_copy, self.max_depth - 1, False, float('-inf'), float('inf'))
            
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move or valid_moves[0]
    
    def _minimax(self, game: SquartGame, depth: int, is_maximizing: bool, alpha: float, beta: float) -> float:
        """Minimax algorithm with Alpha-Beta pruning"""
        if depth == 0 or game.status == GameStatus.FINISHED:
            return self._evaluate_position(game)
        
        valid_moves = game.get_valid_moves(game.current_player)
        if not valid_moves:
            return self._evaluate_position(game)
        
        if is_maximizing:
            max_eval = float('-inf')
            for move in valid_moves:
                game_copy = game.copy()
                game_copy.make_move(move["x"], move["y"], move["orientation"])
                eval_score = self._minimax(game_copy, depth - 1, False, alpha, beta)
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break  # Beta cutoff
            return max_eval
        else:
            min_eval = float('inf')
            for move in valid_moves:
                game_copy = game.copy()
                game_copy.make_move(move["x"], move["y"], move["orientation"])
                eval_score = self._minimax(game_copy, depth - 1, True, alpha, beta)
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break  # Alpha cutoff
            return min_eval
    
    def _evaluate_position(self, game: SquartGame) -> float:
        """Evaluate the current position"""
        if game.status == GameStatus.FINISHED:
            if game.winner == Player.PLAYER1:
                return 1000  # Player 1 wins
            elif game.winner == Player.PLAYER2:
                return -1000  # Player 2 wins
            else:
                return 0  # Draw
        
        # Heuristic evaluation
        score = 0
        
        # Count available moves for each player
        player1_moves = len(game.get_valid_moves(Player.PLAYER1))
        player2_moves = len(game.get_valid_moves(Player.PLAYER2))
        
        # Mobility advantage
        score += (player1_moves - player2_moves) * 10
        
        # Center control bonus
        center_score = self._evaluate_center_control(game)
        score += center_score
        
        # Blocking opponent moves
        blocking_score = self._evaluate_blocking(game)
        score += blocking_score
        
        return score
    
    def _evaluate_center_control(self, game: SquartGame) -> float:
        """Evaluate center control"""
        center_x = game.board_size // 2
        center_y = game.board_size // 2
        score = 0
        
        # Check center area
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                x, y = center_x + dx, center_y + dy
                if 0 <= x < game.board_size and 0 <= y < game.board_size:
                    if game.board[y][x] == CellType.HORIZONTAL:
                        score += 5
                    elif game.board[y][x] == CellType.VERTICAL:
                        score -= 5
        
        return score
    
    def _evaluate_blocking(self, game: SquartGame) -> float:
        """Evaluate how well we're blocking opponent moves"""
        score = 0
        
        # Count opponent's potential moves
        opponent = Player.PLAYER2 if game.current_player == Player.PLAYER1 else Player.PLAYER1
        opponent_moves = game.get_valid_moves(opponent)
        
        # Fewer opponent moves is better
        score -= len(opponent_moves) * 2
        
        return score


def create_ai_player(difficulty: str = AIDifficulty.MEDIUM) -> SquartAI:
    """Create an AI player with specified difficulty"""
    return SquartAI(difficulty)


def get_ai_move(game: SquartGame, difficulty: str = AIDifficulty.MEDIUM) -> Optional[Dict[str, Any]]:
    """Get an AI move for a game"""
    ai = SquartAI(difficulty)
    return ai.get_move(game)


def test_ai_performance():
    """Test AI performance against random moves"""
    wins = 0
    total_games = 10
    
    for _ in range(total_games):
        game = SquartGame(7)
        ai = SquartAI(AIDifficulty.MEDIUM)
        
        while game.status == GameStatus.ACTIVE:
            if game.current_player == Player.PLAYER1:
                # AI move
                move = ai.get_move(game)
                if move:
                    game.make_move(move["x"], move["y"], move["orientation"])
            else:
                # Random move
                valid_moves = game.get_valid_moves(game.current_player)
                if valid_moves:
                    move = random.choice(valid_moves)
                    game.make_move(move["x"], move["y"], move["orientation"])
                else:
                    break
        
        if game.winner == Player.PLAYER1:
            wins += 1
    
    win_rate = wins / total_games
    print(f"AI win rate: {win_rate:.2%}")
    return win_rate


if __name__ == "__main__":
    # Test AI performance
    test_ai_performance()
