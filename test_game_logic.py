#!/usr/bin/env python3
"""
Test Squart game logic and AI
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.game.squart_logic import SquartGame, Player, GameStatus, CellType
from backend.app.game.ai import SquartAI, AIDifficulty
import time


def test_basic_game_logic():
    """Test basic game logic"""
    print("🧪 Testing Basic Game Logic")
    print("=" * 40)
    
    # Create a new game
    game = SquartGame(7)
    print(f"✅ Game created with board size: {game.board_size}")
    
    # Print initial board
    print("\n📋 Initial board:")
    game.print_board()
    
    # Test valid moves
    valid_moves = game.get_valid_moves(game.current_player)
    print(f"\n🎯 Valid moves for {game.current_player.value}: {len(valid_moves)}")
    
    # Make a move
    if valid_moves:
        move = valid_moves[0]
        print(f"\n🎮 Making move: {move}")
        success = game.make_move(move["x"], move["y"], move["orientation"])
        print(f"✅ Move successful: {success}")
        
        if success:
            print("\n📋 Board after move:")
            game.print_board()
    
    return game


def test_ai_performance():
    """Test AI performance"""
    print("\n🤖 Testing AI Performance")
    print("=" * 40)
    
    # Test different AI difficulties
    difficulties = [AIDifficulty.EASY, AIDifficulty.MEDIUM, AIDifficulty.HARD]
    
    for difficulty in difficulties:
        print(f"\n🧠 Testing {difficulty} AI...")
        
        ai = SquartAI(difficulty)
        game = SquartGame(7)
        
        moves_made = 0
        start_time = time.time()
        
        while game.status == GameStatus.ACTIVE and moves_made < 20:
            move = ai.get_move(game)
            if move:
                success = game.make_move(move["x"], move["y"], move["orientation"])
                if success:
                    moves_made += 1
                else:
                    break
            else:
                break
        
        end_time = time.time()
        thinking_time = end_time - start_time
        
        print(f"   Moves made: {moves_made}")
        print(f"   Thinking time: {thinking_time:.2f}s")
        print(f"   Game status: {game.status.value}")
        if game.winner:
            print(f"   Winner: {game.winner.value}")


def test_game_completion():
    """Test a complete game"""
    print("\n🎮 Testing Complete Game")
    print("=" * 40)
    
    game = SquartGame(7)
    move_count = 0
    
    print("Starting game...")
    game.print_board()
    
    while game.status == GameStatus.ACTIVE and move_count < 50:
        valid_moves = game.get_valid_moves(game.current_player)
        if not valid_moves:
            print("No valid moves available!")
            break
        
        # Make a random move
        move = valid_moves[0]  # Take first valid move
        success = game.make_move(move["x"], move["y"], move["orientation"])
        
        if success:
            move_count += 1
            print(f"\nMove {move_count}: {game.current_player.value} -> {move}")
            game.print_board()
        else:
            print("Invalid move!")
            break
    
    print(f"\n🏁 Game finished!")
    print(f"Total moves: {move_count}")
    print(f"Status: {game.status.value}")
    if game.winner:
        print(f"Winner: {game.winner.value}")


def test_ai_vs_ai():
    """Test AI vs AI game"""
    print("\n🤖🤖 Testing AI vs AI")
    print("=" * 40)
    
    game = SquartGame(7)
    ai1 = SquartAI(AIDifficulty.MEDIUM)
    ai2 = SquartAI(AIDifficulty.EASY)
    
    move_count = 0
    
    while game.status == GameStatus.ACTIVE and move_count < 50:
        if game.current_player == Player.PLAYER1:
            ai = ai1
        else:
            ai = ai2
        
        move = ai.get_move(game)
        if move:
            success = game.make_move(move["x"], move["y"], move["orientation"])
            if success:
                move_count += 1
                print(f"Move {move_count}: {game.current_player.value} -> {move}")
            else:
                break
        else:
            break
    
    print(f"\n🏁 AI vs AI game finished!")
    print(f"Total moves: {move_count}")
    print(f"Status: {game.status.value}")
    if game.winner:
        print(f"Winner: {game.winner.value}")


def main():
    """Run all tests"""
    print("🎮 SquartThree Game Logic Tests")
    print("=" * 50)
    
    try:
        # Test basic game logic
        game = test_basic_game_logic()
        
        # Test AI performance
        test_ai_performance()
        
        # Test complete game
        test_game_completion()
        
        # Test AI vs AI
        test_ai_vs_ai()
        
        print("\n✅ All tests completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
