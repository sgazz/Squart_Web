#!/usr/bin/env python3
"""
Simple test for Squart game logic
"""

from backend.app.game.squart_logic import SquartGame, Player, GameStatus
from backend.app.game.ai import SquartAI, AIDifficulty


def simple_test():
    """Simple test of game logic"""
    print("🧪 Simple Squart Game Test")
    print("=" * 30)
    
    # Create game
    game = SquartGame(7)
    print(f"✅ Game created: {game.board_size}x{game.board_size}")
    
    # Print board
    print("\n📋 Initial board:")
    for i, row in enumerate(game.get_board_for_display()):
        print(f"{i:2d}: {' '.join(row)}")
    
    # Test valid moves
    valid_moves = game.get_valid_moves(game.current_player)
    print(f"\n🎯 Valid moves: {len(valid_moves)}")
    
    # Make a move
    if valid_moves:
        move = valid_moves[0]
        print(f"🎮 Making move: {move}")
        success = game.make_move(move["x"], move["y"], move["orientation"])
        print(f"✅ Move successful: {success}")
        
        print("\n📋 Board after move:")
        for i, row in enumerate(game.get_board_for_display()):
            print(f"{i:2d}: {' '.join(row)}")
    
    # Test AI
    print(f"\n🤖 Testing AI...")
    ai = SquartAI(AIDifficulty.EASY)
    ai_move = ai.get_move(game)
    print(f"AI move: {ai_move}")
    
    print("\n✅ Test completed!")


if __name__ == "__main__":
    simple_test()
