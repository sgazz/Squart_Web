"""
Room model for SquartThree
"""

from sqlalchemy import Column, String, Integer, DateTime, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from app.database import Base


class Room(Base):
    """Room model for multiplayer games"""
    
    __tablename__ = "rooms"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    room_code = Column(String(10), unique=True, nullable=True, index=True)
    max_players = Column(Integer, default=2, nullable=False)
    current_players = Column(Integer, default=0, nullable=False)
    is_private = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    creator = relationship("User", back_populates="created_rooms")
    games = relationship("Game", back_populates="room")
    
    def __repr__(self):
        return f"<Room(id={self.id}, name={self.name}, players={self.current_players}/{self.max_players})>"
