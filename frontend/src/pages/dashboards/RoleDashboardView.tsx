import { useEffect, useState, type ReactNode } from 'react'
import { CheckCircle2, Database, Sparkles } from 'lucide-react'
import { api, ApiError } from '../../lib/api'
import type { DashboardOverview, UserRole } from '../../types/auth'
import { DashboardLayout, type SidebarNavItem } from '../../components/layout/DashboardLayout'

interface RoleDashboardViewProps {
  role: UserRole
  roleLabel: string
  roleAccentClass: string
  navItems: SidebarNavItem[]
  fallbackTitle: string
  fallbackSubtitle: string
  extraSection: ReactNode
}

export function RoleDashboardView({
  role,
  roleLabel,
  roleAccentClass,
  navItems,
  fallbackTitle,
  fallbackSubtitle,
  extraSection,
}: RoleDashboardViewProps) {
  const [overview, setOverview] = useState<DashboardOverview | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let active = true
    const load = async () => {
      try {
        const data = await api.getDashboard(role)
        if (active) {
          setOverview(data)
          setError(null)
        }
      } catch (err) {
        if (active) {
          setError(err instanceof ApiError ? err.message : 'Could not fetch dashboard metrics.')
        }
      }
    }
    void load()
    return () => {
      active = false
    }
  }, [role])

  return (
    <DashboardLayout
      roleLabel={roleLabel}
      roleAccentClass={roleAccentClass}
      navItems={navItems}
      title={overview?.workspace_title ?? fallbackTitle}
      subtitle={overview?.subtitle ?? fallbackSubtitle}
    >
      <div className="space-y-6">
        {/* Status Banner */}
        <div className="glass-surface flex flex-wrap items-center justify-between gap-4 rounded-2xl p-5">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-cobalt-500/20 text-cobalt-300 ring-1 ring-cobalt-400/30">
              <Database className="h-5 w-5" />
            </div>
            <div>
              <p className="text-sm font-semibold text-white">
                {overview?.phase_status ?? 'Loading workspace telemetry...'}
              </p>
              <p className="text-xs text-slate-400">
                Authenticated RBAC session verified against FastAPI & PostgreSQL
              </p>
            </div>
          </div>
          <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-400/30 bg-emerald-500/10 px-3 py-1 text-xs font-medium text-emerald-300">
            <span className="h-1.5 w-1.5 rounded-full bg-emerald-400" />
            Live API Connected
          </span>
        </div>

        {error && (
          <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">
            {error}
          </div>
        )}

        {/* Metrics Grid */}
        <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          {(overview?.metrics ?? []).map((metric) => (
            <div
              key={metric.label}
              className="glass-surface rounded-2xl p-5 transition hover:border-cobalt-400/40"
            >
              <p className="text-xs font-medium text-slate-400">{metric.label}</p>
              <p className="mt-2 text-2xl font-semibold tracking-tight text-white">
                {metric.value}
              </p>
              <p className="mt-1 text-xs text-cobalt-300/90">{metric.hint}</p>
            </div>
          ))}
        </div>

        {/* Role-specific panels + Capabilities */}
        <div className="grid gap-6 lg:grid-cols-3">
          <div className="lg:col-span-2">{extraSection}</div>

          <div className="glass-surface rounded-2xl p-6">
            <div className="flex items-center gap-2 text-sm font-semibold text-white">
              <Sparkles className="h-4 w-4 text-cobalt-300" />
              Workspace Roadmap
            </div>
            <p className="mt-1 text-xs text-slate-400">
              Capabilities enabled across Phase 1 & Phase 2
            </p>
            <ul className="mt-5 space-y-3">
              {(overview?.capabilities ?? []).map((cap) => (
                <li key={cap} className="flex items-start gap-2.5 text-sm text-slate-300">
                  <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-cobalt-300" />
                  <span>{cap}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </DashboardLayout>
  )
}
