"""
User management API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import jwt

from app.database import get_db
from app.models.user import User
from app.core.config import settings

router = APIRouter()


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    """Get current authenticated user"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception
    
    return user


@router.get("/me")
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    return {
        "id": str(current_user.id),
        "username": current_user.username,
        "email": current_user.email,
        "elo_rating": current_user.elo_rating,
        "is_active": current_user.is_active,
        "created_at": current_user.created_at.isoformat(),
        "last_login": current_user.last_login.isoformat() if current_user.last_login else None
    }


@router.put("/me")
async def update_current_user(
    username: str = None,
    email: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update current user information"""
    if username and username != current_user.username:
        # Check if username is already taken
        existing_user = db.query(User).filter(User.username == username).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Username already taken")
        current_user.username = username
    
    if email and email != current_user.email:
        # Check if email is already taken
        existing_user = db.query(User).filter(User.email == email).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already taken")
        current_user.email = email
    
    db.commit()
    return {"message": "User updated successfully"}


@router.get("/leaderboard")
async def get_leaderboard(
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get user leaderboard by ELO rating"""
    users = db.query(User).filter(
        User.is_active == True
    ).order_by(User.elo_rating.desc()).limit(limit).all()
    
    return [
        {
            "rank": i + 1,
            "username": user.username,
            "elo_rating": user.elo_rating
        }
        for i, user in enumerate(users)
    ]


@router.get("/stats/{user_id}")
async def get_user_stats(
    user_id: str,
    db: Session = Depends(get_db)
):
    """Get user statistics"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Calculate stats (implement based on your needs)
    total_games = 0  # Implement based on Game model
    wins = 0  # Implement based on Game model
    losses = 0  # Implement based on Game model
    
    return {
        "user": {
            "id": str(user.id),
            "username": user.username,
            "elo_rating": user.elo_rating
        },
        "stats": {
            "total_games": total_games,
            "wins": wins,
            "losses": losses,
            "win_rate": wins / total_games if total_games > 0 else 0
        }
    }
