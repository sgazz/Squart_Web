/**
 * Shared TypeScript types for SquartThree
 * Used by both frontend and backend
 */

// User types
export interface User {
  id: string;
  username: string;
  email: string;
  elo_rating: number;
  is_active: boolean;
  created_at: string;
  last_login?: string;
}

// Game types
export interface Game {
  id: string;
  room_id: string;
  player1: User;
  player2?: User;
  board_size: number;
  game_state: GameState;
  status: GameStatus;
  winner?: User;
  created_at: string;
  finished_at?: string;
}

export type GameStatus = 'active' | 'finished' | 'abandoned';

export interface GameState {
  board: BoardCell[][];
  current_player: 'player1' | 'player2';
  move_count: number;
  last_move?: Move;
}

export interface BoardCell {
  x: number;
  y: number;
  type: 'empty' | 'blocked' | 'horizontal' | 'vertical';
  player?: 'player1' | 'player2';
}

// Move types
export interface Move {
  id: string;
  game_id: string;
  player_id: string;
  move_data: MoveData;
  move_number: number;
  created_at: string;
}

export interface MoveData {
  x: number;
  y: number;
  orientation: 'horizontal' | 'vertical';
  timestamp: string;
}

// Room types
export interface Room {
  id: string;
  name: string;
  room_code?: string;
  current_players: number;
  max_players: number;
  is_private: boolean;
  is_active: boolean;
  created_at: string;
  creator: User;
}

// WebSocket message types
export interface WebSocketMessage {
  type: string;
  data?: any;
  timestamp: string;
}

export interface JoinRoomMessage extends WebSocketMessage {
  type: 'join_room';
  data: {
    user_id: string;
    username: string;
  };
}

export interface MakeMoveMessage extends WebSocketMessage {
  type: 'make_move';
  data: {
    move_data: MoveData;
  };
}

export interface ChatMessage extends WebSocketMessage {
  type: 'chat_message';
  data: {
    message: string;
  };
}

export interface PlayerJoinedMessage extends WebSocketMessage {
  type: 'player_joined';
  data: {
    user_id: string;
    username: string;
  };
}

export interface MoveMadeMessage extends WebSocketMessage {
  type: 'move_made';
  data: {
    move_data: MoveData;
    player_id: string;
  };
}

// API Response types
export interface ApiResponse<T = any> {
  success: boolean;
  data?: T;
  message?: string;
  error?: string;
}

export interface AuthResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  user: User;
}

// Game constants
export const GAME_CONSTANTS = {
  MIN_BOARD_SIZE: 5,
  MAX_BOARD_SIZE: 20,
  DEFAULT_BOARD_SIZE: 7,
  MAX_ROOM_PLAYERS: 2,
  MAX_SPECTATORS: 10,
  MOVE_TIME_LIMIT: 300, // 5 minutes in seconds
} as const;

// AI Difficulty levels
export type AIDifficulty = 'easy' | 'medium' | 'hard' | 'expert';

export interface AISettings {
  difficulty: AIDifficulty;
  thinking_time_ms: number;
  max_depth: number;
}

// Game rules
export interface GameRules {
  board_size: number;
  black_field_percentage: number; // 17-19%
  move_time_limit: number;
  ai_difficulty?: AIDifficulty;
}

// Three.js specific types
export interface ThreeJSScene {
  scene: THREE.Scene;
  camera: THREE.Camera;
  renderer: THREE.WebGLRenderer;
  controls: any;
}

export interface GameBoard3D {
  board: THREE.Group;
  tokens: THREE.Group;
  blackFields: THREE.Group;
}

// Store types
export interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
}

export interface GameState {
  currentGame: Game | null;
  board: BoardCell[][];
  currentPlayer: 'player1' | 'player2';
  gameStatus: GameStatus;
  isLoading: boolean;
  error: string | null;
}

export interface SocketState {
  isConnected: boolean;
  roomId: string | null;
  players: User[];
  spectators: User[];
  error: string | null;
}
