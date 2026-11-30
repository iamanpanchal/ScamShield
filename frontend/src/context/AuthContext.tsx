import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from 'react'
import { api, tokenStorage } from '../lib/api'
import type { User, UserRole } from '../types/auth'

interface AuthContextValue {
  user: User | null
  isLoading: boolean
  login: (email: string, password: string) => Promise<User>
  register: (payload: {
    email: string
    full_name: string
    password: string
    role: Exclude<UserRole, 'admin'>
  }) => Promise<User>
  logout: () => void
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined)

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    const bootstrap = async () => {
      if (!tokenStorage.getAccess()) {
        setIsLoading(false)
        return
      }
      try {
        const profile = await api.me()
        setUser(profile)
      } catch {
        tokenStorage.clear()
        setUser(null)
      } finally {
        setIsLoading(false)
      }
    }
    void bootstrap()
  }, [])

  const login = useCallback(async (email: string, password: string) => {
    const res = await api.login({ email, password })
    tokenStorage.setTokens(res.access_token, res.refresh_token)
    setUser(res.user)
    return res.user
  }, [])

  const register = useCallback(
    async (payload: {
      email: string
      full_name: string
      password: string
      role: Exclude<UserRole, 'admin'>
    }) => {
      const res = await api.register(payload)
      tokenStorage.setTokens(res.access_token, res.refresh_token)
      setUser(res.user)
      return res.user
    },
    [],
  )

  const logout = useCallback(() => {
    tokenStorage.clear()
    setUser(null)
  }, [])

  return (
    <AuthContext.Provider value={{ user, isLoading, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) {
    throw new Error('useAuth must be used inside AuthProvider')
  }
  return ctx
}
