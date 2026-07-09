"use client"

import { create } from 'zustand'

interface AuthStore {
  token: string | null
  user: any
  setToken: (token: string) => void
  setUser: (user: any) => void
  logout: () => void
}

export const useAuthStore = create<AuthStore>((set) => ({
  token: null,
  user: null,
  setToken: (token: string) => set({ token }),
  setUser: (user: any) => set({ user }),
  logout: () => set({ token: null, user: null }),
}))