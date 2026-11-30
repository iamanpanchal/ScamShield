import {
  Bot,
  CalendarClock,
  LayoutDashboard,
  Sparkles,
  UserSearch,
  Users,
} from 'lucide-react'
import type { SidebarNavItem } from '../../components/layout/DashboardLayout'
import { RoleDashboardView } from './RoleDashboardView'

const RECRUITER_NAV: SidebarNavItem[] = [
  { label: 'Pipeline Hub', to: '/dashboard/recruiter', icon: LayoutDashboard },
  { label: 'Talent Sourcing', to: '/dashboard/recruiter', icon: UserSearch, badge: 'Agent' },
  { label: 'Candidates', to: '/dashboard/recruiter', icon: Users },
  { label: 'AI Screening', to: '/dashboard/recruiter', icon: Bot, badge: 'Phase 2' },
  { label: 'Interviews', to: '/dashboard/recruiter', icon: CalendarClock },
]

export function RecruiterDashboardPage() {
  return (
    <RoleDashboardView
      role="recruiter"
      roleLabel="Recruiter"
      roleAccentClass="bg-violet-500/20 text-violet-300 border border-violet-400/30"
      navItems={RECRUITER_NAV}
      fallbackTitle="Recruiter Pipeline Hub"
      fallbackSubtitle="Autonomous candidate sourcing, AI screening, and interview orchestration."
      extraSection={
        <div className="glass-surface h-full rounded-2xl p-6">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-base font-semibold text-white">Autonomous Funnel Stages</h2>
              <p className="mt-1 text-xs text-slate-400">
                Backed by <code className="font-mono text-cobalt-300">candidate_applications</code>{' '}
                stages in PostgreSQL.
              </p>
            </div>
            <Sparkles className="h-4 w-4 text-violet-300" />
          </div>
          <div className="mt-5 grid gap-3 sm:grid-cols-4">
            {['Applied', 'AI Screening', 'Interview', 'Offer'].map((stage) => (
              <div
                key={stage}
                className="rounded-xl border border-white/10 bg-navy-900/70 p-4"
              >
                <p className="text-xs font-medium text-slate-400">{stage}</p>
                <p className="mt-2 text-lg font-semibold text-white">0</p>
                <p className="mt-1 text-[11px] text-slate-500">Phase 2 Agent Feed</p>
              </div>
            ))}
          </div>
        </div>
      }
    />
  )
}
