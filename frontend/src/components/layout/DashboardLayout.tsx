import { useState, type ReactNode } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import {
  Bell,
  ChevronRight,
  LogOut,
  Menu,
  Search,
  Sparkles,
  X,
  type LucideIcon,
} from 'lucide-react'
import { useAuth } from '../../context/AuthContext'
import { RecruitXLogo } from '../ui/RecruitXLogo'

export interface SidebarNavItem {
  label: string
  to: string
  icon: LucideIcon
  badge?: string
}

interface DashboardLayoutProps {
  roleLabel: string
  roleAccentClass: string
  navItems: SidebarNavItem[]
  title: string
  subtitle: string
  children: ReactNode
}

export function DashboardLayout({
  roleLabel,
  roleAccentClass,
  navItems,
  title,
  subtitle,
  children,
}: DashboardLayoutProps) {
  const { user, logout } = useAuth()
  const location = useLocation()
  const navigate = useNavigate()
  const [mobileOpen, setMobileOpen] = useState(false)

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  const sidebarContent = (
    <div className="flex h-full flex-col justify-between bg-navy-900/95 px-4 py-5">
      <div className="space-y-6">
        <div className="flex items-center justify-between px-2">
          <Link to="/" className="focus:outline-none">
            <RecruitXLogo />
          </Link>
          <button
            type="button"
            onClick={() => setMobileOpen(false)}
            className="rounded-lg p-1.5 text-slate-400 hover:bg-white/5 hover:text-white lg:hidden"
            aria-label="Close sidebar"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        <div className="rounded-xl border border-white/10 bg-white/[0.03] px-3 py-2.5">
          <div className="flex items-center justify-between">
            <span className="text-[11px] font-medium uppercase tracking-wider text-slate-400">
              Active Workspace
            </span>
            <span
              className={`inline-flex items-center rounded-full px-2 py-0.5 text-[11px] font-semibold ${roleAccentClass}`}
            >
              {roleLabel}
            </span>
          </div>
          <p className="mt-1 truncate text-sm font-medium text-slate-100">
            {user?.full_name ?? 'Workspace Member'}
          </p>
          <p className="truncate text-xs text-slate-400">{user?.email}</p>
        </div>

        <nav className="space-y-1">
          {navItems.map((item) => {
            const Icon = item.icon
            const isActive = location.pathname === item.to
            return (
              <Link
                key={item.to + item.label}
                to={item.to}
                onClick={() => setMobileOpen(false)}
                className={`group flex items-center justify-between rounded-xl px-3 py-2.5 text-sm font-medium transition-all ${
                  isActive
                    ? 'bg-cobalt-500/20 text-white ring-1 ring-cobalt-400/40 shadow-glow-sm'
                    : 'text-slate-400 hover:bg-white/[0.04] hover:text-slate-100'
                }`}
              >
                <span className="flex items-center gap-3">
                  <Icon
                    className={`h-4 w-4 ${
                      isActive ? 'text-cobalt-300' : 'text-slate-500 group-hover:text-slate-300'
                    }`}
                  />
                  {item.label}
                </span>
                {item.badge ? (
                  <span className="rounded-full bg-white/10 px-2 py-0.5 text-[10px] font-medium text-slate-300">
                    {item.badge}
                  </span>
                ) : (
                  isActive && <ChevronRight className="h-3.5 w-3.5 text-cobalt-300" />
                )}
              </Link>
            )
          })}
        </nav>
      </div>

      <div className="space-y-3 border-t border-white/10 pt-4">
        <div className="rounded-xl border border-cobalt-400/20 bg-gradient-to-br from-cobalt-500/10 to-violet-500/10 p-3">
          <div className="flex items-center gap-2 text-xs font-semibold text-cobalt-300">
            <Sparkles className="h-3.5 w-3.5" />
            AI Agent Engine
          </div>
          <p className="mt-1 text-[11px] leading-relaxed text-slate-400">
            Phase 1 foundation active. Multi-agent pipelines unlock in Phase 2.
          </p>
        </div>

        <button
          type="button"
          onClick={handleLogout}
          className="flex w-full items-center justify-center gap-2 rounded-xl border border-white/10 bg-white/[0.03] px-3 py-2 text-sm font-medium text-slate-300 transition hover:border-rose-400/30 hover:bg-rose-500/10 hover:text-rose-200"
        >
          <LogOut className="h-4 w-4" />
          Sign Out
        </button>
      </div>
    </div>
  )

  return (
    <div className="min-h-screen bg-navy-950 text-slate-100">
      <div className="flex min-h-screen">
        {/* Desktop Sidebar */}
        <aside className="hidden w-68 shrink-0 border-r border-white/10 lg:block">{sidebarContent}</aside>

        {/* Mobile Drawer */}
        {mobileOpen && (
          <div className="fixed inset-0 z-50 flex lg:hidden">
            <div
              className="fixed inset-0 bg-black/70 backdrop-blur-sm"
              onClick={() => setMobileOpen(false)}
            />
            <aside className="relative z-10 w-72 border-r border-white/10">{sidebarContent}</aside>
          </div>
        )}

        {/* Main Content */}
        <div className="flex flex-1 flex-col bg-recruitx-hero">
          <header className="sticky top-0 z-30 flex items-center justify-between border-b border-white/10 bg-navy-950/75 px-5 py-3.5 backdrop-blur-xl sm:px-8">
            <div className="flex items-center gap-3">
              <button
                type="button"
                onClick={() => setMobileOpen(true)}
                className="rounded-lg border border-white/10 p-2 text-slate-300 hover:bg-white/5 lg:hidden"
                aria-label="Open navigation"
              >
                <Menu className="h-4 w-4" />
              </button>
              <div>
                <h1 className="text-base font-semibold tracking-tight text-white sm:text-lg">
                  {title}
                </h1>
                <p className="hidden text-xs text-slate-400 sm:block">{subtitle}</p>
              </div>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                onClick={() => navigate('/jobs')}
                className="hidden items-center gap-2 rounded-full border border-white/10 bg-white/[0.04] px-3.5 py-1.5 text-xs text-slate-400 transition hover:bg-white/[0.08] hover:text-slate-200 md:flex"
              >
                <Search className="h-3.5 w-3.5" />
                <span>Search jobs</span>
              </button>
              <button
                type="button"
                aria-label="Notifications"
                onClick={() => window.alert('You have no new notifications.')}
                className="relative rounded-full border border-white/10 bg-white/[0.04] p-2 text-slate-300 transition hover:bg-white/10"
              >
                <Bell className="h-4 w-4" />
                <span className="absolute right-1.5 top-1.5 h-1.5 w-1.5 rounded-full bg-cobalt-400" />
              </button>
            </div>
          </header>

          <main className="flex-1 p-5 sm:p-8">{children}</main>
        </div>
      </div>
    </div>
  )
}
