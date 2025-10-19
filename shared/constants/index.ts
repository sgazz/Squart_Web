/**
 * Shared constants for SquartThree
 */

// API Configuration
export const API_CONFIG = {
  BASE_URL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  WS_URL: import.meta.env.VITE_WS_URL || 'ws://localhost:8000',
  TIMEOUT: 10000,
} as const;

// Game Configuration
export const GAME_CONFIG = {
  MIN_BOARD_SIZE: 5,
  MAX_BOARD_SIZE: 20,
  DEFAULT_BOARD_SIZE: 7,
  MAX_ROOM_PLAYERS: 2,
  MAX_SPECTATORS: 10,
  MOVE_TIME_LIMIT: 300, // 5 minutes in seconds
  BLACK_FIELD_PERCENTAGE: 0.18, // 18% of board
} as const;

// AI Configuration
export const AI_CONFIG = {
  DIFFICULTY_LEVELS: {
    easy: { depth: 2, thinking_time: 500 },
    medium: { depth: 4, thinking_time: 1000 },
    hard: { depth: 6, thinking_time: 2000 },
    expert: { depth: 8, thinking_time: 3000 },
  },
  MAX_THINKING_TIME: 5000,
} as const;

// WebSocket Events
export const WS_EVENTS = {
  // Client to Server
  JOIN_ROOM: 'join_room',
  LEAVE_ROOM: 'leave_room',
  MAKE_MOVE: 'make_move',
  CHAT_MESSAGE: 'chat_message',
  PING: 'ping',
  
  // Server to Client
  PLAYER_JOINED: 'player_joined',
  PLAYER_LEFT: 'player_left',
  MOVE_MADE: 'move_made',
  GAME_STARTED: 'game_started',
  GAME_ENDED: 'game_ended',
  CHAT_MESSAGE: 'chat_message',
  PONG: 'pong',
  ERROR: 'error',
} as const;

// Game Status
export const GAME_STATUS = {
  ACTIVE: 'active',
  FINISHED: 'finished',
  ABANDONED: 'abandoned',
} as const;

// Player Colors
export const PLAYER_COLORS = {
  PLAYER1: '#4facfe', // Blue
  PLAYER2: '#ff6b6b', // Red
  BLACK_FIELD: '#2c3e50', // Dark blue-gray
  EMPTY_FIELD: '#ecf0f1', // Light gray
} as const;

// Token Orientations
export const TOKEN_ORIENTATIONS = {
  HORIZONTAL: 'horizontal',
  VERTICAL: 'vertical',
} as const;

// Three.js Configuration
export const THREE_CONFIG = {
  CAMERA: {
    FOV: 75,
    NEAR: 0.1,
    FAR: 1000,
    POSITION: { x: 0, y: 10, z: 15 },
  },
  LIGHTING: {
    AMBIENT: { color: 0x404040, intensity: 0.6 },
    DIRECTIONAL: { color: 0xffffff, intensity: 0.8, position: { x: 10, y: 10, z: 5 } },
  },
  MATERIALS: {
    BOARD: { color: 0x8b4513, roughness: 0.8, metalness: 0.2 },
    TOKEN_HORIZONTAL: { color: 0x4facfe, roughness: 0.3, metalness: 0.7 },
    TOKEN_VERTICAL: { color: 0xff6b6b, roughness: 0.3, metalness: 0.7 },
    BLACK_FIELD: { color: 0x2c3e50, roughness: 0.9, metalness: 0.1 },
  },
} as const;

// Animation Configuration
export const ANIMATION_CONFIG = {
  TOKEN_PLACEMENT: {
    DURATION: 0.5,
    EASING: 'easeOutBack',
  },
  CAMERA_TRANSITION: {
    DURATION: 1.0,
    EASING: 'easeInOutCubic',
  },
  UI_FADE: {
    DURATION: 0.3,
    EASING: 'easeInOut',
  },
} as const;

// Error Messages
export const ERROR_MESSAGES = {
  NETWORK_ERROR: 'Network connection error. Please check your internet connection.',
  AUTHENTICATION_ERROR: 'Authentication failed. Please log in again.',
  GAME_NOT_FOUND: 'Game not found.',
  INVALID_MOVE: 'Invalid move. Please try again.',
  ROOM_FULL: 'Room is full. Please try another room.',
  ROOM_NOT_FOUND: 'Room not found.',
  UNAUTHORIZED: 'You are not authorized to perform this action.',
  SERVER_ERROR: 'Server error. Please try again later.',
} as const;

// Success Messages
export const SUCCESS_MESSAGES = {
  MOVE_MADE: 'Move made successfully!',
  ROOM_JOINED: 'Successfully joined room!',
  ROOM_LEFT: 'Successfully left room!',
  GAME_STARTED: 'Game started!',
  GAME_ENDED: 'Game ended!',
} as const;

// Local Storage Keys
export const STORAGE_KEYS = {
  ACCESS_TOKEN: 'squart_access_token',
  REFRESH_TOKEN: 'squart_refresh_token',
  USER_DATA: 'squart_user_data',
  GAME_SETTINGS: 'squart_game_settings',
  THEME: 'squart_theme',
} as const;

// Rate Limiting
export const RATE_LIMITS = {
  MOVES_PER_MINUTE: 10,
  LOGIN_ATTEMPTS: 5,
  ROOM_CREATIONS: 3,
  CHAT_MESSAGES: 20,
} as const;

// Development
export const DEV_CONFIG = {
  DEBUG_MODE: import.meta.env.DEV,
  LOG_LEVEL: import.meta.env.DEV ? 'debug' : 'error',
  MOCK_API: import.meta.env.VITE_MOCK_API === 'true',
} as const;
