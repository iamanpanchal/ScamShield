import { useState, type FormEvent } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import {
  ArrowRight,
  Bot,
  Briefcase,
  CalendarDays,
  CheckCircle2,
  Cpu,
  FileSearch,
  LineChart,
  Menu,
  Network,
  Search,
  ShieldCheck,
  Sparkles,
  UserCheck,
  Users,
  X,
} from 'lucide-react'
import { RecruitXLogo } from '../components/ui/RecruitXLogo'
import { useAuth } from '../context/AuthContext'

interface OrbitAvatar {
  initials: string
  role: string
  gradient: string
  positionClass: string
  sizeClass: string
}

const ORBIT_AVATARS: OrbitAvatar[] = [
  {
    initials: 'AK',
    role: 'Staff ML Eng',
    gradient: 'from-amber-400 to-orange-500',
    positionClass: 'left-[14%] top-[23%]',
    sizeClass: 'h-10 w-10 text-xs',
  },
  {
    initials: 'NR',
    role: 'Product Lead',
    gradient: 'from-rose-400 to-amber-500',
    positionClass: 'left-[22%] top-[36%]',
    sizeClass: 'h-12 w-12 text-sm',
  },
  {
    initials: 'SL',
    role: 'Systems Arch',
    gradient: 'from-teal-400 to-cyan-500',
    positionClass: 'left-[9%] top-[44%]',
    sizeClass: 'h-10 w-10 text-xs',
  },
  {
    initials: 'MJ',
    role: 'Backend Eng',
    gradient: 'from-indigo-400 to-blue-600',
    positionClass: 'left-[19%] top-[59%]',
    sizeClass: 'h-12 w-12 text-sm',
  },
  {
    initials: 'EC',
    role: 'Founding Eng',
    gradient: 'from-violet-400 to-purple-600',
    positionClass: 'left-[11%] top-[73%]',
    sizeClass: 'h-9 w-9 text-xs',
  },
  {
    initials: 'DL',
    role: 'AI Researcher',
    gradient: 'from-sky-400 to-indigo-500',
    positionClass: 'right-[20%] top-[29%]',
    sizeClass: 'h-12 w-12 text-sm',
  },
  {
    initials: 'KT',
    role: 'Design Lead',
    gradient: 'from-blue-400 to-violet-500',
    positionClass: 'right-[10%] top-[37%]',
    sizeClass: 'h-9 w-9 text-xs',
  },
  {
    initials: 'RP',
    role: 'Data Eng',
    gradient: 'from-emerald-400 to-teal-600',
    positionClass: 'right-[7%] top-[51%]',
    sizeClass: 'h-10 w-10 text-xs',
  },
  {
    initials: 'ZM',
    role: 'Security Eng',
    gradient: 'from-fuchsia-400 to-rose-500',
    positionClass: 'right-[16%] top-[58%]',
    sizeClass: 'h-11 w-11 text-xs',
  },
  {
    initials: 'TW',
    role: 'Platform Eng',
    gradient: 'from-cyan-400 to-blue-500',
    positionClass: 'right-[11%] top-[75%]',
    sizeClass: 'h-10 w-10 text-xs',
  },
]

const WORKSPACES = [
  {
    title: 'HR Command Center',
    role: 'HR',
    icon: Briefcase,
    description:
      'Manage hiring requisitions, headcount approvals, department pipelines, and offer governance.',
    accent: 'text-cobalt-300 bg-cobalt-500/15 border-cobalt-400/30',
  },
  {
    title: 'Recruiter Pipeline Hub',
    role: 'Recruiter',
    icon: Users,
    description:
      'Source top talent, review AI-ranked shortlists, coordinate interviews, and accelerate velocity.',
    accent: 'text-violet-400 bg-violet-500/15 border-violet-400/30',
  },
  {
    title: 'Candidate Portal',
    role: 'Candidate',
    icon: UserCheck,
    description:
      'Transparent application tracking, scheduled AI or live interviews, and direct status feedback.',
    accent: 'text-sky-300 bg-sky-500/15 border-sky-400/30',
  },
  {
    title: 'Platform Admin Console',
    role: 'Admin',
    icon: ShieldCheck,
    description:
      'Role-based access control, PostgreSQL telemetry, audit trails, and AI agent guardrails.',
    accent: 'text-indigo-300 bg-indigo-500/15 border-indigo-400/30',
  },
]

const AGENT_NODES = [
  { name: 'Orchestrator', detail: 'Coordinates multi-agent hiring workflows' },
  { name: 'Sourcing Agent', detail: 'Discovers & matches top candidates' },
  { name: 'Screening Agent', detail: 'Parses resumes & runs rubric checks' },
  { name: 'Interview Agent', detail: 'Conducts structured AI interviews' },
  { name: 'Evaluation Agent', detail: 'Generates evidence-backed scorecards' },
  { name: 'Scheduling Agent', detail: 'Automates calendar & comms handoffs' },
]

const PLATFORM_FEATURES = [
  { title: 'Candidate Management', text: 'Organize profiles, skills and recruiter context in one searchable place.', icon: Users },
  { title: 'Job Management', text: 'Set clear requirements and keep every requisition moving.', icon: Briefcase },
  { title: 'AI Candidate Matching', text: 'Compare explicit skills and evidence to a job’s requirements.', icon: Search },
  { title: 'Recruitment Pipeline', text: 'Track handoffs from sourcing through decision.', icon: Network },
  { title: 'Resume Intelligence', text: 'Surface the skill evidence candidates have actually provided.', icon: FileSearch },
  { title: 'Recruitment Analytics', text: 'See operational signals across your hiring work.', icon: LineChart },
]

const WORKFLOW = ['Create a Job', 'Discover Candidates', 'AI-Assisted Matching', 'Resume Screening', 'Interview & Assessment', 'Recruiter Review', 'Hiring Decision']

export function LandingPage() {
  const [email, setEmail] = useState('')
  const [menuOpen, setMenuOpen] = useState(false)
  const navigate = useNavigate()
  const { user } = useAuth()

  const handleHeroSubmit = (e: FormEvent) => {
    e.preventDefault()
    const query = email.trim() ? `?email=${encodeURIComponent(email.trim())}` : ''
    navigate(`/register${query}`)
  }

  return (
    <div className="min-h-screen bg-navy-950 text-slate-100">
      {/* Main Hero Canvas */}
      <div className="mx-auto max-w-[1440px] px-3 pt-3 sm:px-6 sm:pt-6">
        <section className="relative overflow-hidden rounded-[28px] border border-white/10 bg-recruitx-frame shadow-panel">
          {/* Concentric dashed orbital rings */}
          <div className="pointer-events-none absolute inset-0 flex items-center justify-center">
            <div className="h-[520px] w-[520px] rounded-full border border-dashed border-white/[0.08] sm:h-[680px] sm:w-[680px]" />
            <div className="absolute h-[760px] w-[760px] rounded-full border border-dashed border-white/[0.07] sm:h-[960px] sm:w-[960px]" />
            <div className="absolute h-[1040px] w-[1040px] rounded-full border border-dashed border-white/[0.05] sm:h-[1240px] sm:w-[1240px]" />
          </div>

          {/* Floating orbital candidate avatars (desktop/tablet) */}
          <div className="pointer-events-none hidden md:block">
            {ORBIT_AVATARS.map((avatar) => (
              <div
                key={avatar.initials}
                className={`absolute ${avatar.positionClass} flex items-center gap-2`}
              >
                <div
                  className={`${avatar.sizeClass} flex items-center justify-center rounded-full bg-gradient-to-br ${avatar.gradient} font-semibold text-white ring-4 ring-navy-900/90 shadow-lg`}
                >
                  {avatar.initials}
                </div>
              </div>
            ))}
          </div>

          {/* Top Navigation Bar */}
          <header className="relative z-20 mx-auto flex max-w-6xl items-center justify-between px-6 py-6 sm:px-10">
            <Link to="/">
              <RecruitXLogo />
            </Link>

            <nav className="hidden items-center gap-8 text-sm font-medium text-slate-300/90 md:flex">
              <a href="#product" className="transition hover:text-white">
                Product
              </a>
              <a href="#workspaces" className="transition hover:text-white">
                Solutions
              </a>
              <a href="#agents" className="transition hover:text-white">
                AI Agents
              </a>
              <a href="#architecture" className="transition hover:text-white">
                Enterprise
              </a>
            </nav>

            <div className="flex items-center gap-3">
              {user ? (
                <Link
                  to={`/dashboard/${user.role}`}
                  className="btn-primary-glow inline-flex items-center gap-2 rounded-xl px-4 py-2 text-sm font-semibold text-white transition"
                >
                  Open Dashboard
                  <ArrowRight className="h-4 w-4" />
                </Link>
              ) : (
                <>
                  <Link
                    to="/login"
                    className="rounded-xl border border-white/15 bg-white/[0.04] px-4 py-2 text-sm font-medium text-slate-200 transition hover:border-white/25 hover:bg-white/[0.08]"
                  >
                    Log In
                  </Link>
                  <Link
                    to="/register"
                    className="btn-primary-glow inline-flex items-center gap-1.5 rounded-xl px-4 py-2 text-sm font-semibold text-white transition"
                  >
                    Sign Up
                    <ArrowRight className="h-3.5 w-3.5" />
                  </Link>
                </>
              )}
              <button onClick={() => setMenuOpen(!menuOpen)} aria-label="Toggle navigation" aria-expanded={menuOpen} className="rounded-lg border border-white/10 p-2 text-slate-200 md:hidden">
                {menuOpen ? <X className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
              </button>
            </div>
          </header>

          {menuOpen && <nav className="relative z-30 mx-5 mb-3 rounded-2xl border border-white/10 bg-navy-900/95 p-2 md:hidden">
            {['Product', 'Solutions', 'AI Agents', 'Enterprise'].map((item, index) => <a onClick={() => setMenuOpen(false)} key={item} href={['#product', '#workspaces', '#agents', '#workflow'][index]} className="block rounded-lg px-3 py-2.5 text-sm text-slate-200 hover:bg-white/5">{item}</a>)}
          </nav>}

          {/* Hero Centerpiece */}
          <div className="relative z-20 mx-auto flex max-w-3xl flex-col items-center px-6 pb-24 pt-12 text-center sm:pb-32 sm:pt-16">
            <div className="glass-pill mb-8 inline-flex items-center gap-2.5 rounded-full px-4 py-1.5 text-xs font-medium text-slate-200">
              <span className="text-slate-300">Autonomous Talent Intelligence</span>
              <span className="inline-flex h-5 items-center rounded bg-cobalt-500/80 px-1.5 font-mono text-[10px] font-semibold text-white">
                AI
              </span>
              <span className="text-slate-200">RecruitX</span>
            </div>

            <h1 className="text-4xl font-semibold tracking-tight text-white sm:text-6xl sm:leading-[1.08]">
              Hire the best
              <br />
              candidates{' '}
              <span className="relative inline-flex items-baseline font-serif text-[1.12em] font-normal italic text-cobalt-300">
                faster
                <Sparkles className="ml-1.5 h-6 w-6 -translate-y-4 text-cobalt-300 sm:h-7 sm:w-7" />
              </span>
            </h1>

            <p className="mt-6 max-w-xl text-sm leading-relaxed text-slate-300/85 sm:text-base">
              Reduce recruiting overhead, interview more candidates autonomously, and make
              higher-conviction hiring decisions with RecruitX AI.
            </p>

            <form
              onSubmit={handleHeroSubmit}
              className="glass-pill mt-10 flex w-full max-w-md items-center rounded-2xl p-1.5 transition focus-within:border-cobalt-400/60"
            >
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="What's your work email?"
                aria-label="Work email"
                className="w-full bg-transparent px-4 py-2.5 text-sm text-white placeholder:text-slate-400 focus:outline-none"
              />
              <button
                type="submit"
                className="btn-primary-glow shrink-0 rounded-xl px-5 py-2.5 text-sm font-semibold text-white transition"
              >
                See RecruitX
              </button>
            </form>

            <div
              id="product"
              className="mt-8 flex flex-wrap items-center justify-center gap-x-6 gap-y-2 text-xs text-slate-400"
            >
              <span className="inline-flex items-center gap-1.5">
                <CheckCircle2 className="h-3.5 w-3.5 text-cobalt-300" />
                Role-based HR, Recruiter, Candidate & Admin Portals
              </span>
              <span className="inline-flex items-center gap-1.5">
                <CheckCircle2 className="h-3.5 w-3.5 text-cobalt-300" />
                PostgreSQL + FastAPI Foundation
              </span>
            </div>
          </div>
        </section>
      </div>

      {/* Platform Features */}
      <section id="platform" className="mx-auto max-w-[1440px] px-6 py-24">
        <div className="mb-12 text-center">
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-cobalt-300">Recruiting, connected</p>
          <h2 className="mt-3 text-3xl font-semibold tracking-tight text-white sm:text-4xl">Everything you need to hire smarter.</h2>
          <p className="mx-auto mt-3 max-w-2xl text-sm text-slate-400">A focused operating system for structured requisitions, candidate context and transparent review.</p>
        </div>
        <div className="grid gap-4 md:grid-cols-3">
          {PLATFORM_FEATURES.map(({ title, text, icon: Icon }, index) => <article key={title} className={`glass-surface group rounded-2xl p-6 transition duration-300 hover:-translate-y-1 hover:border-cobalt-400/50 ${index === 0 || index === 3 ? 'md:col-span-2' : ''}`}>
            <Icon className="h-5 w-5 text-cobalt-300" />
            <h3 className="mt-8 text-lg font-semibold text-white">{title}</h3>
            <p className="mt-2 text-sm leading-relaxed text-slate-400">{text}</p>
          </article>)}
        </div>
      </section>

      {/* Workspaces Showcase */}
      <section id="workspaces" className="mx-auto max-w-6xl px-6 py-20">
        <div className="mb-12 text-center">
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-cobalt-300">
            Unified Platform
          </p>
          <h2 className="mt-3 text-3xl font-semibold tracking-tight text-white sm:text-4xl">
            Four role-isolated workspaces, one autonomous core
          </h2>
          <p className="mx-auto mt-3 max-w-2xl text-sm text-slate-400">
            Every stakeholder receives a tailored workspace protected by JWT authentication and
            strict backend role-based access control.
          </p>
        </div>

        <div className="grid gap-5 md:grid-cols-2">
          {WORKSPACES.map((ws) => {
            const Icon = ws.icon
            return (
              <div
                key={ws.title}
                className="glass-surface group rounded-2xl p-6 transition hover:border-cobalt-400/40"
              >
                <div className="flex items-center justify-between">
                  <div className={`inline-flex rounded-xl border p-2.5 ${ws.accent}`}>
                    <Icon className="h-5 w-5" />
                  </div>
                  <span className="rounded-full border border-white/10 bg-white/[0.04] px-3 py-1 text-xs font-medium text-slate-300">
                    {ws.role} Role
                  </span>
                </div>
                <h3 className="mt-5 text-lg font-semibold text-white">{ws.title}</h3>
                <p className="mt-2 text-sm leading-relaxed text-slate-400">{ws.description}</p>
              </div>
            )
          })}
        </div>
      </section>

      {/* AI Agent System Preview */}
      <section id="agents" className="mx-auto max-w-6xl px-6 pb-24">
        <div
          id="architecture"
          className="glass-surface relative overflow-hidden rounded-3xl p-8 sm:p-10"
        >
          <div className="flex flex-col justify-between gap-6 md:flex-row md:items-end">
            <div>
              <div className="inline-flex items-center gap-2 rounded-full border border-violet-400/30 bg-violet-500/10 px-3 py-1 text-xs font-medium text-violet-300">
                <Bot className="h-3.5 w-3.5" />
                Phase 1 Scaffold Ready • Phase 2 Activation
              </div>
              <h2 className="mt-4 text-2xl font-semibold text-white sm:text-3xl">
                Modular Multi-Agent Hiring Architecture
              </h2>
              <p className="mt-2 max-w-2xl text-sm text-slate-400">
                Structured under <code className="font-mono text-cobalt-300">ai_agents/</code> with
                clean orchestrator, memory, tool, and prompt boundaries ready for autonomous
                execution in Phase 2.
              </p>
            </div>
            <Link
              to="/register"
              className="btn-primary-glow inline-flex shrink-0 items-center gap-2 rounded-xl px-5 py-2.5 text-sm font-semibold text-white"
            >
              Launch Workspace
              <ArrowRight className="h-4 w-4" />
            </Link>
          </div>

          <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {AGENT_NODES.map((agent) => (
              <div
                key={agent.name}
                className="rounded-2xl border border-white/10 bg-navy-900/70 p-4"
              >
                <div className="flex items-center gap-2.5 text-sm font-semibold text-white">
                  <Cpu className="h-4 w-4 text-cobalt-300" />
                  {agent.name}
                </div>
                <p className="mt-1.5 text-xs text-slate-400">{agent.detail}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Recruiter-led Workflow */}
      <section id="workflow" className="mx-auto max-w-[1440px] px-6 py-24">
        <div className="mb-12 text-center">
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-cobalt-300">Human-led, AI-supported</p>
          <h2 className="mt-3 text-3xl font-semibold tracking-tight text-white sm:text-4xl">From job description to confident hiring.</h2>
          <p className="mx-auto mt-3 max-w-2xl text-sm text-slate-400">Every consequential decision remains with the recruiter, with evidence available for review.</p>
        </div>
        <ol className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {WORKFLOW.map((step, index) => <li key={step} className="glass-surface rounded-2xl p-5"><span className="font-mono text-xs text-cobalt-300">0{index + 1}</span><CalendarDays className="mt-5 h-5 w-5 text-violet-300" /><h3 className="mt-5 font-semibold text-white">{step}</h3><p className="mt-2 text-xs leading-relaxed text-slate-400">{index === 6 ? 'The hiring team makes the final decision.' : 'A clear, reviewable step in the hiring workflow.'}</p></li>)}
        </ol>
      </section>

      <section className="mx-3 mb-3 rounded-[28px] border border-cobalt-400/25 bg-gradient-to-br from-cobalt-600/40 via-navy-800 to-violet-500/30 px-6 py-20 text-center">
        <h2 className="text-3xl font-semibold tracking-tight text-white sm:text-5xl">Your next great hire starts here.</h2>
        <p className="mx-auto mt-4 max-w-xl text-sm text-slate-200">Create a workspace to connect job requirements, candidate evidence and recruiter judgment.</p>
        <div className="mt-8 flex justify-center gap-3"><Link to="/register" className="rounded-xl bg-white px-5 py-3 text-sm font-semibold text-navy-950">Get started</Link><Link to="/login" className="rounded-xl border border-white/20 bg-white/10 px-5 py-3 text-sm font-semibold text-white">Login</Link></div>
      </section>

      {/* Footer */}
      <footer className="border-t border-white/10 py-8">
        <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-4 px-6 text-xs text-slate-500 sm:flex-row">
          <RecruitXLogo />
          <p>RecruitX • Autonomous AI Recruitment Platform • Phase 1 Foundation</p>
        </div>
      </footer>
    </div>
  )
}
