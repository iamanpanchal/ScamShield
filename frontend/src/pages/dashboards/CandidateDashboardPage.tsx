import {
  Briefcase,
  Calendar,
  FileText,
  LayoutDashboard,
  MessageSquare,
  UserCheck,
} from 'lucide-react'
import type { SidebarNavItem } from '../../components/layout/DashboardLayout'
import { RoleDashboardView } from './RoleDashboardView'

const CANDIDATE_NAV: SidebarNavItem[] = [
  { label: 'My Portal', to: '/dashboard/candidate', icon: LayoutDashboard },
  { label: 'Open Roles', to: '/dashboard/candidate', icon: Briefcase },
  { label: 'Applications', to: '/dashboard/candidate', icon: FileText },
  { label: 'Interviews', to: '/dashboard/candidate', icon: Calendar, badge: 'AI' },
  { label: 'Feedback', to: '/dashboard/candidate', icon: MessageSquare },
  { label: 'Profile', to: '/dashboard/candidate', icon: UserCheck },
]

export function CandidateDashboardPage() {
  return (
    <RoleDashboardView
      role="candidate"
      roleLabel="Candidate"
      roleAccentClass="bg-sky-500/20 text-sky-300 border border-sky-400/30"
      navItems={CANDIDATE_NAV}
      fallbackTitle="Candidate Portal"
      fallbackSubtitle="Track applications, prepare for AI interviews, and manage your career profile."
      extraSection={
        <div className="glass-surface h-full rounded-2xl p-6">
          <h2 className="text-base font-semibold text-white">Application Journey & Readiness</h2>
          <p className="mt-1 text-xs text-slate-400">
            Your dedicated portal for transparent interview scheduling and autonomous feedback.
          </p>
          <div className="mt-5 space-y-3">
            <div className="flex items-center justify-between rounded-xl border border-white/10 bg-navy-900/70 px-4 py-3.5">
              <div>
                <p className="text-sm font-medium text-white">Profile & Identity Verified</p>
                <p className="text-xs text-slate-400">JWT session active with candidate scope</p>
              </div>
              <span className="rounded-full bg-emerald-500/15 px-2.5 py-1 text-xs font-medium text-emerald-300">
                Complete
              </span>
            </div>
            <div className="flex items-center justify-between rounded-xl border border-white/10 bg-navy-900/70 px-4 py-3.5">
              <div>
                <p className="text-sm font-medium text-white">AI Interview Room</p>
                <p className="text-xs text-slate-400">
                  Interactive conversational interview engine activates in Phase 2
                </p>
              </div>
              <span className="rounded-full bg-cobalt-500/20 px-2.5 py-1 text-xs font-medium text-cobalt-300">
                Standby
              </span>
            </div>
          </div>
        </div>
      }
    />
  )
}
