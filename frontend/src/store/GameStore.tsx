import { create } from 'zustand';
import { Game, BoardCell, GameStatus } from '@shared/types';

interface GameStoreState {
  currentGame: Game | null;
  board: BoardCell[][];
  currentPlayer: 'player1' | 'player2';
  gameStatus: GameStatus;
  isLoading: boolean;
  error: string | null;
}

interface GameStoreActions {
  setGame: (game: Game) => void;
  updateBoard: (board: BoardCell[][]) => void;
  makeMove: (x: number, y: number, orientation: 'horizontal' | 'vertical') => void;
  setCurrentPlayer: (player: 'player1' | 'player2') => void;
  setGameStatus: (status: GameStatus) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  resetGame: () => void;
}

export const useGameStore = create<GameStoreState & GameStoreActions>((set, get) => ({
  // State
  currentGame: null,
  board: [],
  currentPlayer: 'player1',
  gameStatus: 'active',
  isLoading: false,
  error: null,

  // Actions
  setGame: (game: Game) => {
    set({ 
      currentGame: game,
      board: game.game_state.board,
      currentPlayer: game.game_state.current_player,
      gameStatus: game.status
    });
  },

  updateBoard: (board: BoardCell[][]) => {
    set({ board });
  },

  makeMove: (x: number, y: number, orientation: 'horizontal' | 'vertical') => {
    const { board, currentPlayer } = get();
    
    // TODO: Implement actual move logic
    console.log('Making move:', { x, y, orientation, currentPlayer });
    
    // Update board state
    const newBoard = [...board];
    if (newBoard[y] && newBoard[y][x]) {
      newBoard[y][x].type = orientation;
      newBoard[y][x].player = currentPlayer;
    }
    
    set({ 
      board: newBoard,
      currentPlayer: currentPlayer === 'player1' ? 'player2' : 'player1'
    });
  },

  setCurrentPlayer: (player: 'player1' | 'player2') => {
    set({ currentPlayer: player });
  },

  setGameStatus: (status: GameStatus) => {
    set({ gameStatus: status });
  },

  setLoading: (loading: boolean) => {
    set({ isLoading: loading });
  },

  setError: (error: string | null) => {
    set({ error });
  },

  resetGame: () => {
    set({
      currentGame: null,
      board: [],
      currentPlayer: 'player1',
      gameStatus: 'active',
      isLoading: false,
      error: null
    });
  }
}));
