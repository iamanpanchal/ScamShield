import {
  Briefcase,
  Building2,
  ClipboardCheck,
  FileSignature,
  LayoutDashboard,
  ShieldCheck,
} from 'lucide-react'
import type { SidebarNavItem } from '../../components/layout/DashboardLayout'
import { RoleDashboardView } from './RoleDashboardView'

const HR_NAV: SidebarNavItem[] = [
  { label: 'Overview', to: '/dashboard/hr', icon: LayoutDashboard },
  { label: 'Requisitions', to: '/dashboard/hr', icon: Briefcase, badge: 'Phase 2' },
  { label: 'Approvals', to: '/dashboard/hr', icon: ClipboardCheck, badge: 'Queue' },
  { label: 'Offers & Comp', to: '/dashboard/hr', icon: FileSignature },
  { label: 'Departments', to: '/dashboard/hr', icon: Building2 },
  { label: 'Compliance', to: '/dashboard/hr', icon: ShieldCheck },
]

export function HRDashboardPage() {
  return (
    <RoleDashboardView
      role="hr"
      roleLabel="HR Lead"
      roleAccentClass="bg-cobalt-500/20 text-cobalt-300 border border-cobalt-400/30"
      navItems={HR_NAV}
      fallbackTitle="HR Command Center"
      fallbackSubtitle="Workforce planning, requisition approvals, and hiring governance."
      extraSection={
        <div className="glass-surface h-full rounded-2xl p-6">
          <h2 className="text-base font-semibold text-white">Requisition & Approval Pipeline</h2>
          <p className="mt-1 text-xs text-slate-400">
            Structured layout ready for live PostgreSQL requisition CRUD and agent triggers.
          </p>
          <div className="mt-5 grid gap-3 sm:grid-cols-3">
            {['Drafting', 'Budget Review', 'Approved & Open'].map((stage) => (
              <div
                key={stage}
                className="rounded-xl border border-white/10 bg-navy-900/70 p-4"
              >
                <p className="text-xs font-medium text-slate-400">{stage}</p>
                <p className="mt-2 text-lg font-semibold text-white">Ready</p>
                <p className="mt-1 text-[11px] text-slate-500">Schema: job_requisitions</p>
              </div>
            ))}
          </div>
        </div>
      }
    />
  )
}
