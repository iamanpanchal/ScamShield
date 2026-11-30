export type UserRole = 'admin' | 'hr' | 'recruiter' | 'candidate'

export interface User {
  id: string
  email: string
  full_name: string
  role: UserRole
  is_active: boolean
  is_verified: boolean
  organization_id: string | null
  created_at: string
}

export interface TokenResponse {
  access_token: string
  refresh_token: string
  token_type: string
  user: User
}

export interface DashboardMetric {
  label: string
  value: string
  hint: string
}

export interface DashboardOverview {
  role: UserRole
  workspace_title: string
  subtitle: string
  phase_status: string
  metrics: DashboardMetric[]
  capabilities: string[]
}

export interface HealthStatus {
  status: string
  service: string
  environment: string
  database: {
    connected: boolean
    database: string
    user: string
    version: string
  }
}
