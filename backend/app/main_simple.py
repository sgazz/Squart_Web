"""
SquartThree Backend - Simple FastAPI Application (without database)
Main entry point for the backend server
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from contextlib import asynccontextmanager
from typing import Dict, List
import json
import asyncio
from datetime import datetime
from app.game.squart_logic import SquartGame, Player, GameStatus
from app.game.ai import SquartAI, AIDifficulty


# Simple in-memory storage
active_connections: Dict[str, List[WebSocket]] = {}
connection_metadata: Dict[WebSocket, dict] = {}
active_games: Dict[str, SquartGame] = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    print("🚀 SquartThree Backend Server Starting...")
    yield
    # Shutdown
    print("🛑 SquartThree Backend Server Shutting down...")


# Create FastAPI app
app = FastAPI(
    title="SquartThree API",
    description="Backend API for Squart 3D multiplayer game",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "SquartThree API", 
        "version": "1.0.0",
        "status": "running",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy", 
        "service": "squart-backend",
        "active_connections": len(active_connections),
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/api/rooms")
async def get_rooms():
    """Get list of available rooms"""
    return {
        "rooms": [
            {
                "id": "room-1",
                "name": "Quick Match",
                "current_players": 1,
                "max_players": 2,
                "is_private": False,
                "created_at": datetime.utcnow().isoformat()
            },
            {
                "id": "room-2", 
                "name": "Tournament Room",
                "current_players": 0,
                "max_players": 2,
                "is_private": False,
                "created_at": datetime.utcnow().isoformat()
            }
        ]
    }


@app.post("/api/rooms")
async def create_room(name: str, is_private: bool = False):
    """Create a new room"""
    room_id = f"room-{len(active_connections) + 1}"
    return {
        "id": room_id,
        "name": name,
        "is_private": is_private,
        "max_players": 2,
        "current_players": 0,
        "created_at": datetime.utcnow().isoformat()
    }


@app.post("/api/games/{room_id}/start")
async def start_game(room_id: str, board_size: int = 7):
    """Start a new game in a room"""
    if room_id not in active_games:
        active_games[room_id] = SquartGame(board_size)
        print(f"🎮 Started new game in room {room_id} with board size {board_size}")
    
    game = active_games[room_id]
    return {
        "room_id": room_id,
        "game_state": game.get_game_state(),
        "message": "Game started successfully"
    }


@app.get("/api/games/{room_id}/state")
async def get_game_state(room_id: str):
    """Get current game state"""
    if room_id not in active_games:
        return {"error": "Game not found"}
    
    game = active_games[room_id]
    return {
        "room_id": room_id,
        "game_state": game.get_game_state()
    }


@app.get("/api/games/{room_id}/valid-moves")
async def get_valid_moves(room_id: str):
    """Get valid moves for current player"""
    if room_id not in active_games:
        return {"error": "Game not found"}
    
    game = active_games[room_id]
    valid_moves = game.get_valid_moves(game.current_player)
    
    return {
        "room_id": room_id,
        "current_player": game.current_player.value,
        "valid_moves": valid_moves
    }


@app.websocket("/ws/{room_id}")
async def websocket_endpoint(websocket: WebSocket, room_id: str):
    """WebSocket endpoint for real-time game communication"""
    await websocket.accept()
    
    if room_id not in active_connections:
        active_connections[room_id] = []
    
    active_connections[room_id].append(websocket)
    connection_metadata[websocket] = {
        "room_id": room_id,
        "connected_at": datetime.utcnow(),
        "user_id": None
    }
    
    print(f"🔌 New connection to room {room_id}")
    
    # Notify room about new connection
    await broadcast_to_room(room_id, {
        "type": "player_connected",
        "message": "New player connected to room",
        "timestamp": datetime.utcnow().isoformat()
    }, exclude=websocket)
    
    try:
        while True:
            data = await websocket.receive_text()
            await handle_message(room_id, data, websocket)
    except WebSocketDisconnect:
        print(f"🔌 Connection disconnected from room {room_id}")
        if room_id in active_connections:
            if websocket in active_connections[room_id]:
                active_connections[room_id].remove(websocket)
            
            if not active_connections[room_id]:
                del active_connections[room_id]
        
        if websocket in connection_metadata:
            del connection_metadata[websocket]


async def broadcast_to_room(room_id: str, message: dict, exclude: WebSocket = None):
    """Broadcast a message to all connections in a room"""
    if room_id not in active_connections:
        return
    
    tasks = []
    for connection in active_connections[room_id]:
        if connection != exclude:
            tasks.append(send_personal_message(message, connection))
    
    if tasks:
        await asyncio.gather(*tasks, return_exceptions=True)


async def send_personal_message(message: dict, websocket: WebSocket):
    """Send a message to a specific WebSocket connection"""
    try:
        await websocket.send_text(json.dumps(message))
    except Exception as e:
        print(f"❌ Error sending message: {e}")


async def handle_message(room_id: str, data: str, websocket: WebSocket):
    """Handle incoming WebSocket messages"""
    try:
        message = json.loads(data)
        message_type = message.get("type")
        
        print(f"📨 Received message: {message_type} in room {room_id}")
        
        if message_type == "join_room":
            await handle_join_room(message, websocket, room_id)
        elif message_type == "make_move":
            await handle_make_move(message, websocket, room_id)
        elif message_type == "chat_message":
            await handle_chat_message(message, websocket, room_id)
        elif message_type == "ping":
            await send_personal_message({"type": "pong"}, websocket)
        else:
            await send_personal_message({
                "type": "error",
                "message": f"Unknown message type: {message_type}"
            }, websocket)
            
    except json.JSONDecodeError:
        await send_personal_message({
            "type": "error",
            "message": "Invalid JSON format"
        }, websocket)
    except Exception as e:
        await send_personal_message({
            "type": "error",
            "message": f"Server error: {str(e)}"
        }, websocket)


async def handle_join_room(message: dict, websocket: WebSocket, room_id: str):
    """Handle player joining a room"""
    user_id = message.get("user_id", "anonymous")
    username = message.get("username", "Anonymous")
    
    # Update connection metadata
    if websocket in connection_metadata:
        connection_metadata[websocket]["user_id"] = user_id
        connection_metadata[websocket]["username"] = username
    
    # Broadcast to room
    await broadcast_to_room(room_id, {
        "type": "player_joined",
        "user_id": user_id,
        "username": username,
        "timestamp": datetime.utcnow().isoformat()
    }, exclude=websocket)
    
    print(f"👤 Player {username} joined room {room_id}")


async def handle_make_move(message: dict, websocket: WebSocket, room_id: str):
    """Handle game move"""
    move_data = message.get("move_data", {})
    
    # Get or create game for this room
    if room_id not in active_games:
        active_games[room_id] = SquartGame(7)
        print(f"🎮 Created new game for room {room_id}")
    
    game = active_games[room_id]
    
    # Validate and make move
    x = move_data.get("x")
    y = move_data.get("y")
    orientation = move_data.get("orientation")
    
    if game.is_valid_move(x, y, orientation):
        success = game.make_move(x, y, orientation)
        if success:
            print(f"🎮 Valid move made in room {room_id}: {move_data}")
            
            # Broadcast the move to all players
            await broadcast_to_room(room_id, {
                "type": "move_made",
                "move_data": move_data,
                "player_id": connection_metadata.get(websocket, {}).get("user_id"),
                "game_state": game.get_game_state(),
                "timestamp": datetime.utcnow().isoformat()
            })
            
            # Check if game is finished
            if game.status == GameStatus.FINISHED:
                await broadcast_to_room(room_id, {
                    "type": "game_ended",
                    "winner": game.winner.value if game.winner else None,
                    "game_state": game.get_game_state(),
                    "timestamp": datetime.utcnow().isoformat()
                })
                print(f"🏁 Game finished in room {room_id}, winner: {game.winner}")
        else:
            await send_personal_message({
                "type": "error",
                "message": "Move failed"
            }, websocket)
    else:
        await send_personal_message({
            "type": "error",
            "message": "Invalid move"
        }, websocket)


async def handle_chat_message(message: dict, websocket: WebSocket, room_id: str):
    """Handle chat message"""
    chat_data = message.get("chat_data", {})
    username = connection_metadata.get(websocket, {}).get("username", "Anonymous")
    
    await broadcast_to_room(room_id, {
        "type": "chat_message",
        "username": username,
        "message": chat_data.get("message"),
        "timestamp": datetime.utcnow().isoformat()
    })
    
    print(f"💬 Chat in room {room_id}: {username}: {chat_data.get('message')}")


if __name__ == "__main__":
    uvicorn.run(
        "app.main_simple:app",
        host="0.0.0.0",
        port=8000,
        reload=True if os.getenv("ENVIRONMENT") == "development" else False
    )
