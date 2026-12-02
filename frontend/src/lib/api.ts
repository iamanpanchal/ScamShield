import type { DashboardOverview, HealthStatus, TokenResponse, User, UserRole } from '../types/auth'

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL?.replace(/\/$/, '') || 'http://localhost:8000/api/v1'

const ACCESS_TOKEN_KEY = 'recruitx_access_token'
const REFRESH_TOKEN_KEY = 'recruitx_refresh_token'

const storage = () => (typeof window !== 'undefined' ? window.localStorage : undefined)

export const tokenStorage = {
  getAccess: () => storage()?.getItem(ACCESS_TOKEN_KEY) ?? null,
  getRefresh: () => storage()?.getItem(REFRESH_TOKEN_KEY) ?? null,
  setTokens: (access: string, refresh: string) => {
    storage()?.setItem(ACCESS_TOKEN_KEY, access)
    storage()?.setItem(REFRESH_TOKEN_KEY, refresh)
  },
  clear: () => {
    storage()?.removeItem(ACCESS_TOKEN_KEY)
    storage()?.removeItem(REFRESH_TOKEN_KEY)
  },
}

export class ApiError extends Error {
  status: number

  constructor(message: string, status: number) {
    super(message)
    this.status = status
  }
}

async function request<T>(path: string, init: RequestInit = {}, retry = true): Promise<T> {
  const headers = new Headers(init.headers)
  const isFormData = typeof FormData !== 'undefined' && init.body instanceof FormData
  if (!headers.has('Content-Type') && init.body && !isFormData) {
    headers.set('Content-Type', 'application/json')
  }

  const accessToken = tokenStorage.getAccess()
  if (accessToken && !headers.has('Authorization')) {
    headers.set('Authorization', `Bearer ${accessToken}`)
  }

  const response = await fetch(`${API_BASE_URL}${path}`, { ...init, headers })

  if (response.status === 401 && retry && tokenStorage.getRefresh()) {
    const refreshed = await tryRefreshToken()
    if (refreshed) {
      return request<T>(path, init, false)
    }
  }

  if (!response.ok) {
    let detail = `Request failed (${response.status})`
    try {
      const payload = (await response.json()) as { detail?: string }
      if (payload.detail) {
        detail = payload.detail
      }
    } catch {
      // ignore non-JSON error body
    }
    throw new ApiError(detail, response.status)
  }

  if (response.status === 204) {
    return undefined as T
  }
  const text = await response.text()
  return (text ? JSON.parse(text) : undefined) as T
}

async function tryRefreshToken(): Promise<boolean> {
  const refresh = tokenStorage.getRefresh()
  if (!refresh) return false

  try {
    const res = await fetch(`${API_BASE_URL}/auth/refresh`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh_token: refresh }),
    })
    if (!res.ok) {
      tokenStorage.clear()
      return false
    }
    const data = (await res.json()) as TokenResponse
    tokenStorage.setTokens(data.access_token, data.refresh_token)
    return true
  } catch {
    tokenStorage.clear()
    return false
  }
}

export const api = {
  request,
  health: () => request<HealthStatus>('/health'),

  register: (payload: {
    email: string
    full_name: string
    password: string
    role?: 'candidate'
  }) =>
    request<TokenResponse>('/auth/register', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  login: (payload: { email: string; password: string }) =>
    request<TokenResponse>('/auth/login', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  me: () => request<User>('/auth/me'),

  getDashboard: (role: UserRole) => request<DashboardOverview>(`/dashboards/${role}`),

  listUsers: () => request<User[]>('/users'),
}
