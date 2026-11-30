import {
  Activity,
  Bot,
  Database,
  LayoutDashboard,
  ScrollText,
  ShieldAlert,
  Users,
} from 'lucide-react'
import type { SidebarNavItem } from '../../components/layout/DashboardLayout'
import { RoleDashboardView } from './RoleDashboardView'

const ADMIN_NAV: SidebarNavItem[] = [
  { label: 'Admin Console', to: '/dashboard/admin', icon: LayoutDashboard },
  { label: 'Users & RBAC', to: '/dashboard/admin', icon: Users },
  { label: 'PostgreSQL', to: '/dashboard/admin', icon: Database },
  { label: 'AI Agent Fleet', to: '/dashboard/admin', icon: Bot, badge: '10 Mods' },
  { label: 'Audit Ledger', to: '/dashboard/admin', icon: ScrollText },
  { label: 'Security', to: '/dashboard/admin', icon: ShieldAlert },
]

export function AdminDashboardPage() {
  return (
    <RoleDashboardView
      role="admin"
      roleLabel="Admin"
      roleAccentClass="bg-indigo-500/20 text-indigo-300 border border-indigo-400/30"
      navItems={ADMIN_NAV}
      fallbackTitle="Platform Admin Console"
      fallbackSubtitle="System security, RBAC governance, PostgreSQL telemetry, and AI agent oversight."
      extraSection={
        <div className="glass-surface h-full rounded-2xl p-6">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-base font-semibold text-white">
                System Infrastructure & RBAC Matrix
              </h2>
              <p className="mt-1 text-xs text-slate-400">
                Live platform governance backed by Alembic-migrated PostgreSQL tables.
              </p>
            </div>
            <Activity className="h-4 w-4 text-cobalt-300" />
          </div>
          <div className="mt-5 grid gap-3 sm:grid-cols-2">
            {[
              { title: 'PostgreSQL Engine', status: 'recruitx_db connected' },
              { title: 'RBAC Enforcement', status: '4 roles isolated (JWT)' },
              { title: 'Audit Logging', status: 'audit_logs active' },
              { title: 'AI Agent Scaffold', status: 'ai_agents/ structured' },
            ].map((item) => (
              <div
                key={item.title}
                className="rounded-xl border border-white/10 bg-navy-900/70 p-4"
              >
                <p className="text-sm font-medium text-white">{item.title}</p>
                <p className="mt-1 font-mono text-xs text-cobalt-300">{item.status}</p>
              </div>
            ))}
          </div>
        </div>
      }
    />
  )
}
