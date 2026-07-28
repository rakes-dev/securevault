import { create } from "zustand";

interface AuthState {
  accessToken: string | null;
  refreshToken: string | null;
  masterKey: string | null;  // base64-encoded AES key, stored in memory only
  setTokens: (access: string, refresh: string) => void;
  setMasterKey: (key: string) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  accessToken: null,
  refreshToken: null,
  masterKey: null,
  setTokens: (access, refresh) => set({ accessToken: access, refreshToken: refresh }),
  setMasterKey: (key) => set({ masterKey: key }),
  logout: () => set({ accessToken: null, refreshToken: null, masterKey: null }),
}));
