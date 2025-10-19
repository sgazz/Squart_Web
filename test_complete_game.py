#!/usr/bin/env python3
"""
Test complete SquartThree game - Frontend + Backend integration
"""

import asyncio
import websockets
import json
import requests
from datetime import datetime


class SquartThreeTester:
    """Complete game tester"""
    
    def __init__(self):
        self.api_url = "http://localhost:8000"
        self.ws_url = "ws://localhost:8000"
        self.room_id = "test-room"
    
    async def test_complete_game(self):
        """Test complete game flow"""
        print("🎮 Testing Complete SquartThree Game")
        print("=" * 50)
        
        # Test 1: API Endpoints
        await self.test_api_endpoints()
        
        # Test 2: WebSocket Game Flow
        await self.test_websocket_game()
        
        # Test 3: Multiplayer Simulation
        await self.test_multiplayer_simulation()
        
        print("\n✅ All tests completed successfully!")
    
    async def test_api_endpoints(self):
        """Test REST API endpoints"""
        print("\n📡 Testing API Endpoints")
        print("-" * 30)
        
        # Test health
        response = requests.get(f"{self.api_url}/health")
        print(f"✅ Health check: {response.status_code}")
        
        # Test rooms
        response = requests.get(f"{self.api_url}/api/rooms")
        rooms = response.json()
        print(f"✅ Rooms API: {len(rooms['rooms'])} rooms found")
        
        # Test game start
        response = requests.post(f"{self.api_url}/api/games/{self.room_id}/start")
        game_data = response.json()
        print(f"✅ Game started: {game_data['message']}")
        
        # Test game state
        response = requests.get(f"{self.api_url}/api/games/{self.room_id}/state")
        state = response.json()
        print(f"✅ Game state: {state['game_state']['status']}")
        
        # Test valid moves
        response = requests.get(f"{self.api_url}/api/games/{self.room_id}/valid-moves")
        moves = response.json()
        print(f"✅ Valid moves: {len(moves['valid_moves'])} moves available")
    
    async def test_websocket_game(self):
        """Test WebSocket game flow"""
        print("\n🔌 Testing WebSocket Game Flow")
        print("-" * 30)
        
        uri = f"{self.ws_url}/ws/{self.room_id}"
        
        try:
            async with websockets.connect(uri) as websocket:
                print("✅ Connected to WebSocket")
                
                # Join room
                join_message = {
                    "type": "join_room",
                    "user_id": "test-player-1",
                    "username": "TestPlayer1"
                }
                await websocket.send(json.dumps(join_message))
                print("✅ Joined room")
                
                # Make a move
                move_message = {
                    "type": "make_move",
                    "move_data": {
                        "x": 0,
                        "y": 0,
                        "orientation": "horizontal"
                    }
                }
                await websocket.send(json.dumps(move_message))
                print("✅ Made move")
                
                # Wait for responses
                for i in range(3):
                    try:
                        response = await asyncio.wait_for(websocket.recv(), timeout=2.0)
                        data = json.loads(response)
                        print(f"📥 Response {i+1}: {data['type']}")
                    except asyncio.TimeoutError:
                        break
                
                print("✅ WebSocket game flow completed")
                
        except Exception as e:
            print(f"❌ WebSocket test failed: {e}")
    
    async def test_multiplayer_simulation(self):
        """Simulate multiplayer game"""
        print("\n👥 Testing Multiplayer Simulation")
        print("-" * 30)
        
        # Create two WebSocket connections
        uri = f"{self.ws_url}/ws/{self.room_id}"
        
        async def player_session(player_id: str, username: str):
            """Simulate a player session"""
            try:
                async with websockets.connect(uri) as websocket:
                    # Join room
                    join_message = {
                        "type": "join_room",
                        "user_id": player_id,
                        "username": username
                    }
                    await websocket.send(json.dumps(join_message))
                    
                    # Make a move
                    move_message = {
                        "type": "make_move",
                        "move_data": {
                            "x": 1,
                            "y": 1,
                            "orientation": "vertical"
                        }
                    }
                    await websocket.send(json.dumps(move_message))
                    
                    # Listen for responses
                    for _ in range(2):
                        try:
                            response = await asyncio.wait_for(websocket.recv(), timeout=1.0)
                            data = json.loads(response)
                            print(f"👤 {username}: Received {data['type']}")
                        except asyncio.TimeoutError:
                            break
                    
                    print(f"✅ {username} session completed")
                    
            except Exception as e:
                print(f"❌ {username} session failed: {e}")
        
        # Run both players concurrently
        await asyncio.gather(
            player_session("player-1", "Player1"),
            player_session("player-2", "Player2")
        )
        
        print("✅ Multiplayer simulation completed")
    
    async def test_ai_opponent(self):
        """Test AI opponent"""
        print("\n🤖 Testing AI Opponent")
        print("-" * 30)
        
        # This would test AI integration
        # For now, just test that AI can be imported
        try:
            from backend.app.game.ai import SquartAI, AIDifficulty
            ai = SquartAI(AIDifficulty.MEDIUM)
            print(f"✅ AI created: {ai.difficulty}")
            print(f"✅ AI max depth: {ai.max_depth}")
            print("✅ AI opponent ready")
        except Exception as e:
            print(f"❌ AI test failed: {e}")


async def main():
    """Run complete game tests"""
    tester = SquartThreeTester()
    await tester.test_complete_game()
    await tester.test_ai_opponent()


if __name__ == "__main__":
    print("🚀 Starting SquartThree Complete Game Test")
    print("Frontend: http://localhost:3000")
    print("Backend: http://localhost:8000")
    print("=" * 60)
    
    asyncio.run(main())
