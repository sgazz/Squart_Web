"""
Move model for SquartThree
"""

from sqlalchemy import Column, Integer, DateTime, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from app.database import Base


class Move(Base):
    """Move model for game moves"""
    
    __tablename__ = "moves"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    game_id = Column(UUID(as_uuid=True), ForeignKey("games.id"), nullable=False)
    player_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    move_data = Column(JSON, nullable=False)  # {x, y, orientation, timestamp}
    move_number = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    game = relationship("Game", back_populates="moves")
    player = relationship("User", back_populates="moves")
    
    def __repr__(self):
        return f"<Move(id={self.id}, game={self.game_id}, player={self.player_id}, move={self.move_number})>"
