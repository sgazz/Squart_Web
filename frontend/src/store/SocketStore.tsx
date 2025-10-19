import { create } from 'zustand';
import { User } from '@shared/types';

interface SocketState {
  isConnected: boolean;
  roomId: string | null;
  players: User[];
  spectators: User[];
  error: string | null;
}

interface SocketActions {
  connect: (roomId: string) => void;
  disconnect: () => void;
  setConnected: (connected: boolean) => void;
  setRoomId: (roomId: string | null) => void;
  addPlayer: (player: User) => void;
  removePlayer: (playerId: string) => void;
  addSpectator: (spectator: User) => void;
  removeSpectator: (spectatorId: string) => void;
  setError: (error: string | null) => void;
}

export const useSocketStore = create<SocketState & SocketActions>((set, get) => ({
  // State
  isConnected: false,
  roomId: null,
  players: [],
  spectators: [],
  error: null,

  // Actions
  connect: (roomId: string) => {
    // TODO: Implement WebSocket connection
    console.log('Connecting to room:', roomId);
    set({ 
      roomId, 
      isConnected: true, 
      error: null 
    });
  },

  disconnect: () => {
    // TODO: Implement WebSocket disconnection
    console.log('Disconnecting from room');
    set({ 
      isConnected: false, 
      roomId: null, 
      players: [], 
      spectators: [] 
    });
  },

  setConnected: (connected: boolean) => {
    set({ isConnected: connected });
  },

  setRoomId: (roomId: string | null) => {
    set({ roomId });
  },

  addPlayer: (player: User) => {
    const { players } = get();
    if (!players.find(p => p.id === player.id)) {
      set({ players: [...players, player] });
    }
  },

  removePlayer: (playerId: string) => {
    const { players } = get();
    set({ players: players.filter(p => p.id !== playerId) });
  },

  addSpectator: (spectator: User) => {
    const { spectators } = get();
    if (!spectators.find(s => s.id === spectator.id)) {
      set({ spectators: [...spectators, spectator] });
    }
  },

  removeSpectator: (spectatorId: string) => {
    const { spectators } = get();
    set({ spectators: spectators.filter(s => s.id !== spectatorId) });
  },

  setError: (error: string | null) => {
    set({ error });
  }
}));
