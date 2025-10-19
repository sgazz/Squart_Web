#!/usr/bin/env python3
"""
Test WebSocket connection to SquartThree backend
"""

import asyncio
import websockets
import json
from datetime import datetime


async def test_websocket():
    """Test WebSocket connection and messaging"""
    uri = "ws://localhost:8000/ws/test-room"
    
    try:
        print("🔌 Connecting to WebSocket...")
        async with websockets.connect(uri) as websocket:
            print("✅ Connected successfully!")
            
            # Test 1: Join room
            print("\n📨 Test 1: Joining room...")
            join_message = {
                "type": "join_room",
                "user_id": "test-user-1",
                "username": "TestPlayer"
            }
            await websocket.send(json.dumps(join_message))
            
            # Wait for response
            response = await websocket.recv()
            print(f"📥 Response: {response}")
            
            # Test 2: Make a move
            print("\n📨 Test 2: Making a move...")
            move_message = {
                "type": "make_move",
                "move_data": {
                    "x": 3,
                    "y": 3,
                    "orientation": "horizontal"
                }
            }
            await websocket.send(json.dumps(move_message))
            
            # Wait for response
            response = await websocket.recv()
            print(f"📥 Response: {response}")
            
            # Test 3: Send chat message
            print("\n📨 Test 3: Sending chat message...")
            chat_message = {
                "type": "chat_message",
                "chat_data": {
                    "message": "Hello from test client!"
                }
            }
            await websocket.send(json.dumps(chat_message))
            
            # Wait for response
            response = await websocket.recv()
            print(f"📥 Response: {response}")
            
            # Test 4: Ping
            print("\n📨 Test 4: Ping...")
            ping_message = {"type": "ping"}
            await websocket.send(json.dumps(ping_message))
            
            # Wait for response
            response = await websocket.recv()
            print(f"📥 Response: {response}")
            
            print("\n✅ All tests completed successfully!")
            
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    print("🧪 Testing SquartThree WebSocket Connection")
    print("=" * 50)
    asyncio.run(test_websocket())
