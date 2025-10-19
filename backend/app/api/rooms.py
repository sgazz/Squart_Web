"""
Room management API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
import random
import string

from app.database import get_db
from app.models.room import Room
from app.models.user import User
from app.api.users import get_current_user

router = APIRouter()


def generate_room_code(length: int = 6) -> str:
    """Generate a random room code"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))


@router.get("/")
async def get_rooms(
    limit: int = 20,
    is_private: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Get list of available rooms"""
    query = db.query(Room).filter(Room.is_active == True)
    
    if is_private is not None:
        query = query.filter(Room.is_private == is_private)
    
    rooms = query.order_by(Room.created_at.desc()).limit(limit).all()
    
    return [
        {
            "id": str(room.id),
            "name": room.name,
            "room_code": room.room_code,
            "current_players": room.current_players,
            "max_players": room.max_players,
            "is_private": room.is_private,
            "created_at": room.created_at.isoformat(),
            "creator": room.creator.username
        }
        for room in rooms
    ]


@router.post("/")
async def create_room(
    name: str,
    is_private: bool = False,
    max_players: int = 2,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new room"""
    # Generate room code for private rooms
    room_code = None
    if is_private:
        room_code = generate_room_code()
        # Ensure code is unique
        while db.query(Room).filter(Room.room_code == room_code).first():
            room_code = generate_room_code()
    
    room = Room(
        name=name,
        room_code=room_code,
        max_players=max_players,
        is_private=is_private,
        created_by=current_user.id
    )
    
    db.add(room)
    db.commit()
    db.refresh(room)
    
    return {
        "id": str(room.id),
        "name": room.name,
        "room_code": room.room_code,
        "max_players": room.max_players,
        "is_private": room.is_private,
        "created_at": room.created_at.isoformat()
    }


@router.get("/{room_id}")
async def get_room(
    room_id: str,
    db: Session = Depends(get_db)
):
    """Get room details"""
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    
    return {
        "id": str(room.id),
        "name": room.name,
        "room_code": room.room_code,
        "current_players": room.current_players,
        "max_players": room.max_players,
        "is_private": room.is_private,
        "is_active": room.is_active,
        "created_at": room.created_at.isoformat(),
        "creator": room.creator.username
    }


@router.post("/{room_id}/join")
async def join_room(
    room_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Join a room"""
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    
    if not room.is_active:
        raise HTTPException(status_code=400, detail="Room is not active")
    
    if room.current_players >= room.max_players:
        raise HTTPException(status_code=400, detail="Room is full")
    
    # Increment player count
    room.current_players += 1
    db.commit()
    
    return {"message": "Successfully joined room"}


@router.post("/{room_id}/leave")
async def leave_room(
    room_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Leave a room"""
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    
    if room.current_players > 0:
        room.current_players -= 1
        db.commit()
    
    return {"message": "Successfully left room"}


@router.post("/join-by-code")
async def join_room_by_code(
    room_code: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Join a room using room code"""
    room = db.query(Room).filter(Room.room_code == room_code).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    
    if not room.is_active:
        raise HTTPException(status_code=400, detail="Room is not active")
    
    if room.current_players >= room.max_players:
        raise HTTPException(status_code=400, detail="Room is full")
    
    # Increment player count
    room.current_players += 1
    db.commit()
    
    return {
        "message": "Successfully joined room",
        "room": {
            "id": str(room.id),
            "name": room.name,
            "current_players": room.current_players,
            "max_players": room.max_players
        }
    }
