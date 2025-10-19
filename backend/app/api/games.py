"""
Game management API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.database import get_db
from app.models.game import Game
from app.models.room import Room
from app.models.user import User
from app.models.move import Move
from app.api.users import get_current_user

router = APIRouter()


@router.get("/{game_id}")
async def get_game(
    game_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get game details"""
    game = db.query(Game).filter(Game.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    
    # Check if user is part of this game
    if current_user.id not in [game.player1_id, game.player2_id]:
        raise HTTPException(status_code=403, detail="Not authorized to view this game")
    
    return {
        "id": str(game.id),
        "room_id": str(game.room_id),
        "player1": {
            "id": str(game.player1_id),
            "username": game.player1.username
        },
        "player2": {
            "id": str(game.player2_id),
            "username": game.player2.username
        } if game.player2 else None,
        "board_size": game.board_size,
        "game_state": game.game_state,
        "status": game.status,
        "winner": {
            "id": str(game.winner_id),
            "username": game.winner.username
        } if game.winner else None,
        "created_at": game.created_at.isoformat(),
        "finished_at": game.finished_at.isoformat() if game.finished_at else None
    }


@router.post("/{game_id}/move")
async def make_move(
    game_id: str,
    x: int,
    y: int,
    orientation: str,  # "horizontal" or "vertical"
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Make a move in the game"""
    game = db.query(Game).filter(Game.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    
    # Check if game is active
    if game.status != "active":
        raise HTTPException(status_code=400, detail="Game is not active")
    
    # Check if it's user's turn (implement turn logic)
    # For now, allow any player to move
    
    # Validate move (implement game logic validation)
    if not is_valid_move(game, x, y, orientation):
        raise HTTPException(status_code=400, detail="Invalid move")
    
    # Create move record
    move_number = db.query(Move).filter(Move.game_id == game_id).count() + 1
    move = Move(
        game_id=game_id,
        player_id=current_user.id,
        move_data={
            "x": x,
            "y": y,
            "orientation": orientation,
            "timestamp": datetime.utcnow().isoformat()
        },
        move_number=move_number
    )
    
    db.add(move)
    
    # Update game state (implement game logic)
    updated_game_state = update_game_state(game.game_state, x, y, orientation)
    game.game_state = updated_game_state
    
    # Check for win condition
    winner = check_win_condition(updated_game_state, game.board_size)
    if winner:
        game.winner_id = winner
        game.status = "finished"
        game.finished_at = datetime.utcnow()
    
    db.commit()
    
    return {
        "message": "Move made successfully",
        "move_number": move_number,
        "game_state": updated_game_state,
        "winner": winner
    }


@router.get("/{game_id}/moves")
async def get_game_moves(
    game_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all moves for a game"""
    game = db.query(Game).filter(Game.id == game_id).first()
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    
    # Check if user is part of this game
    if current_user.id not in [game.player1_id, game.player2_id]:
        raise HTTPException(status_code=403, detail="Not authorized to view this game")
    
    moves = db.query(Move).filter(Move.game_id == game_id).order_by(Move.move_number).all()
    
    return [
        {
            "move_number": move.move_number,
            "player_id": str(move.player_id),
            "move_data": move.move_data,
            "created_at": move.created_at.isoformat()
        }
        for move in moves
    ]


@router.get("/user/{user_id}")
async def get_user_games(
    user_id: str,
    limit: int = 20,
    status: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get games for a specific user"""
    # Check if user is requesting their own games or is authorized
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    query = db.query(Game).filter(
        (Game.player1_id == user_id) | (Game.player2_id == user_id)
    )
    
    if status:
        query = query.filter(Game.status == status)
    
    games = query.order_by(Game.created_at.desc()).limit(limit).all()
    
    return [
        {
            "id": str(game.id),
            "opponent": {
                "id": str(game.player2_id if game.player1_id == user_id else game.player1_id),
                "username": game.player2.username if game.player1_id == user_id else game.player1.username
            },
            "board_size": game.board_size,
            "status": game.status,
            "winner": str(game.winner_id) if game.winner_id else None,
            "created_at": game.created_at.isoformat(),
            "finished_at": game.finished_at.isoformat() if game.finished_at else None
        }
        for game in games
    ]


def is_valid_move(game: Game, x: int, y: int, orientation: str) -> bool:
    """Validate if a move is legal"""
    # Implement game logic validation
    # Check if position is within bounds
    # Check if position is not already occupied
    # Check if move follows game rules
    return True  # Placeholder


def update_game_state(current_state: dict, x: int, y: int, orientation: str) -> dict:
    """Update game state after a move"""
    # Implement game state update logic
    # Update board with new move
    return current_state  # Placeholder


def check_win_condition(game_state: dict, board_size: int) -> Optional[str]:
    """Check if there's a winner"""
    # Implement win condition logic
    # Return winner user_id if game is won, None otherwise
    return None  # Placeholder
