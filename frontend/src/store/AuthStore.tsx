import { create } from 'zustand';
import { User } from '@shared/types';

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
}

interface AuthActions {
  login: (username: string, password: string) => Promise<void>;
  register: (username: string, email: string, password: string) => Promise<void>;
  logout: () => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
}

export const useAuthStore = create<AuthState & AuthActions>((set) => ({
  // State
  user: null,
  isAuthenticated: false,
  isLoading: false,
  error: null,

  // Actions
  login: async (username: string, password: string) => {
    set({ isLoading: true, error: null });
    try {
      // TODO: Implement actual login API call
      console.log('Login attempt:', { username, password });
      
      // Mock successful login
      const mockUser: User = {
        id: '1',
        username,
        email: 'user@example.com',
        elo_rating: 1200,
        is_active: true,
        created_at: new Date().toISOString(),
        last_login: new Date().toISOString()
      };
      
      set({ 
        user: mockUser, 
        isAuthenticated: true, 
        isLoading: false, 
        error: null 
      });
    } catch (error) {
      set({ 
        error: error instanceof Error ? error.message : 'Login failed', 
        isLoading: false 
      });
    }
  },

  register: async (username: string, email: string, password: string) => {
    set({ isLoading: true, error: null });
    try {
      // TODO: Implement actual registration API call
      console.log('Register attempt:', { username, email, password });
      
      // Mock successful registration
      const mockUser: User = {
        id: '1',
        username,
        email,
        elo_rating: 1200,
        is_active: true,
        created_at: new Date().toISOString()
      };
      
      set({ 
        user: mockUser, 
        isAuthenticated: true, 
        isLoading: false, 
        error: null 
      });
    } catch (error) {
      set({ 
        error: error instanceof Error ? error.message : 'Registration failed', 
        isLoading: false 
      });
    }
  },

  logout: () => {
    set({ 
      user: null, 
      isAuthenticated: false, 
      error: null 
    });
  },

  setLoading: (loading: boolean) => {
    set({ isLoading: loading });
  },

  setError: (error: string | null) => {
    set({ error });
  }
}));
