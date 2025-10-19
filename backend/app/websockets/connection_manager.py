"""
WebSocket connection manager for handling real-time game communication
"""

from fastapi import WebSocket
from typing import Dict, List
import json
import asyncio
from datetime import datetime


class ConnectionManager:
    """Manages WebSocket connections for rooms"""
    
    def __init__(self):
        # Active connections by room_id
        self.active_connections: Dict[str, List[WebSocket]] = {}
        # Connection metadata
        self.connection_metadata: Dict[WebSocket, dict] = {}
    
    async def connect(self, websocket: WebSocket, room_id: str):
        """Accept a new WebSocket connection"""
        await websocket.accept()
        
        if room_id not in self.active_connections:
            self.active_connections[room_id] = []
        
        self.active_connections[room_id].append(websocket)
        self.connection_metadata[websocket] = {
            "room_id": room_id,
            "connected_at": datetime.utcnow(),
            "user_id": None
        }
        
        # Notify room about new connection
        await self.broadcast_to_room(room_id, {
            "type": "player_connected",
            "message": "New player connected to room",
            "timestamp": datetime.utcnow().isoformat()
        }, exclude=websocket)
    
    def disconnect(self, websocket: WebSocket, room_id: str):
        """Remove a WebSocket connection"""
        if room_id in self.active_connections:
            if websocket in self.active_connections[room_id]:
                self.active_connections[room_id].remove(websocket)
            
            # Clean up empty rooms
            if not self.active_connections[room_id]:
                del self.active_connections[room_id]
        
        # Clean up metadata
        if websocket in self.connection_metadata:
            del self.connection_metadata[websocket]
    
    async def send_personal_message(self, message: dict, websocket: WebSocket):
        """Send a message to a specific WebSocket connection"""
        try:
            await websocket.send_text(json.dumps(message))
        except Exception as e:
            print(f"Error sending personal message: {e}")
    
    async def broadcast_to_room(self, room_id: str, message: dict, exclude: WebSocket = None):
        """Broadcast a message to all connections in a room"""
        if room_id not in self.active_connections:
            return
        
        # Create tasks for all connections
        tasks = []
        for connection in self.active_connections[room_id]:
            if connection != exclude:
                tasks.append(self.send_personal_message(message, connection))
        
        # Execute all tasks concurrently
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
    
    async def handle_message(self, room_id: str, data: str, websocket: WebSocket):
        """Handle incoming WebSocket messages"""
        try:
            message = json.loads(data)
            message_type = message.get("type")
            
            if message_type == "join_room":
                await self.handle_join_room(message, websocket, room_id)
            elif message_type == "make_move":
                await self.handle_make_move(message, websocket, room_id)
            elif message_type == "chat_message":
                await self.handle_chat_message(message, websocket, room_id)
            elif message_type == "ping":
                await self.send_personal_message({"type": "pong"}, websocket)
            else:
                await self.send_personal_message({
                    "type": "error",
                    "message": f"Unknown message type: {message_type}"
                }, websocket)
                
        except json.JSONDecodeError:
            await self.send_personal_message({
                "type": "error",
                "message": "Invalid JSON format"
            }, websocket)
        except Exception as e:
            await self.send_personal_message({
                "type": "error",
                "message": f"Server error: {str(e)}"
            }, websocket)
    
    async def handle_join_room(self, message: dict, websocket: WebSocket, room_id: str):
        """Handle player joining a room"""
        user_id = message.get("user_id")
        username = message.get("username")
        
        # Update connection metadata
        if websocket in self.connection_metadata:
            self.connection_metadata[websocket]["user_id"] = user_id
            self.connection_metadata[websocket]["username"] = username
        
        # Broadcast to room
        await self.broadcast_to_room(room_id, {
            "type": "player_joined",
            "user_id": user_id,
            "username": username,
            "timestamp": datetime.utcnow().isoformat()
        }, exclude=websocket)
    
    async def handle_make_move(self, message: dict, websocket: WebSocket, room_id: str):
        """Handle game move"""
        move_data = message.get("move_data", {})
        
        # Validate move (implement game logic here)
        # For now, just broadcast the move
        
        await self.broadcast_to_room(room_id, {
            "type": "move_made",
            "move_data": move_data,
            "player_id": self.connection_metadata.get(websocket, {}).get("user_id"),
            "timestamp": datetime.utcnow().isoformat()
        })
    
    async def handle_chat_message(self, message: dict, websocket: WebSocket, room_id: str):
        """Handle chat message"""
        chat_data = message.get("chat_data", {})
        username = self.connection_metadata.get(websocket, {}).get("username", "Anonymous")
        
        await self.broadcast_to_room(room_id, {
            "type": "chat_message",
            "username": username,
            "message": chat_data.get("message"),
            "timestamp": datetime.utcnow().isoformat()
        })
