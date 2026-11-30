import { useState, type FormEvent } from 'react'
import { Link, useNavigate, useSearchParams } from 'react-router-dom'
import { ArrowRight, Lock, Mail, User as UserIcon } from 'lucide-react'
import { RecruitXLogo } from '../components/ui/RecruitXLogo'
import { useAuth } from '../context/AuthContext'
import { ApiError } from '../lib/api'
import type { UserRole } from '../types/auth'

type RegisterRole = Exclude<UserRole, 'admin'>

const ROLE_OPTIONS: { value: RegisterRole; label: string; hint: string }[] = [
  { value: 'candidate', label: 'Candidate', hint: 'Apply & interview' },
  { value: 'recruiter', label: 'Recruiter', hint: 'Source & screen' },
  { value: 'hr', label: 'HR Lead', hint: 'Approvals & offers' },
]

export function RegisterPage() {
  const [searchParams] = useSearchParams()
  const { register } = useAuth()
  const navigate = useNavigate()

  const [fullName, setFullName] = useState('')
  const [email, setEmail] = useState(searchParams.get('email') ?? '')
  const [password, setPassword] = useState('')
  const [role, setRole] = useState<RegisterRole>('recruiter')
  const [error, setError] = useState<string | null>(null)
  const [submitting, setSubmitting] = useState(false)

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault()
    setError(null)
    setSubmitting(true)
    try {
      const user = await register({
        email,
        full_name: fullName,
        password,
        role,
      })
      navigate(`/dashboard/${user.role}`, { replace: true })
    } catch (err) {
      setError(err instanceof ApiError ? err.message : 'Unable to create account.')
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <div className="flex min-h-screen flex-col justify-center bg-recruitx-hero px-4 py-12">
      <div className="mx-auto w-full max-w-md">
        <div className="mb-8 flex justify-center">
          <Link to="/">
            <RecruitXLogo />
          </Link>
        </div>

        <div className="glass-surface rounded-3xl p-8 shadow-panel">
          <h1 className="text-2xl font-semibold tracking-tight text-white">
            Create your RecruitX account
          </h1>
          <p className="mt-1.5 text-sm text-slate-400">
            Select your workspace role to launch into RecruitX.
          </p>

          {error && (
            <div className="mt-5 rounded-xl border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">
              {error}
            </div>
          )}

          <form onSubmit={handleSubmit} className="mt-6 space-y-4">
            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">Full Name</label>
              <div className="flex items-center gap-2.5 rounded-xl border border-white/10 bg-navy-900/80 px-3.5 py-2.5 focus-within:border-cobalt-400/60">
                <UserIcon className="h-4 w-4 text-slate-400" />
                <input
                  type="text"
                  required
                  minLength={2}
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  placeholder="Alex Rivera"
                  className="w-full bg-transparent text-sm text-white placeholder:text-slate-500 focus:outline-none"
                />
              </div>
            </div>

            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">Work Email</label>
              <div className="flex items-center gap-2.5 rounded-xl border border-white/10 bg-navy-900/80 px-3.5 py-2.5 focus-within:border-cobalt-400/60">
                <Mail className="h-4 w-4 text-slate-400" />
                <input
                  type="email"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="you@company.com"
                  className="w-full bg-transparent text-sm text-white placeholder:text-slate-500 focus:outline-none"
                />
              </div>
            </div>

            <div>
              <label className="mb-1.5 block text-xs font-medium text-slate-300">
                Password (min. 8 characters)
              </label>
              <div className="flex items-center gap-2.5 rounded-xl border border-white/10 bg-navy-900/80 px-3.5 py-2.5 focus-within:border-cobalt-400/60">
                <Lock className="h-4 w-4 text-slate-400" />
                <input
                  type="password"
                  required
                  minLength={8}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="Create a strong password"
                  className="w-full bg-transparent text-sm text-white placeholder:text-slate-500 focus:outline-none"
                />
              </div>
            </div>

            <div>
              <label className="mb-2 block text-xs font-medium text-slate-300">Workspace Role</label>
              <div className="grid grid-cols-3 gap-2">
                {ROLE_OPTIONS.map((option) => {
                  const selected = role === option.value
                  return (
                    <button
                      key={option.value}
                      type="button"
                      onClick={() => setRole(option.value)}
                      className={`rounded-xl border px-3 py-2.5 text-left transition ${
                        selected
                          ? 'border-cobalt-400/60 bg-cobalt-500/20 text-white shadow-glow-sm'
                          : 'border-white/10 bg-navy-900/60 text-slate-400 hover:border-white/20 hover:text-slate-200'
                      }`}
                    >
                      <div className="text-xs font-semibold">{option.label}</div>
                      <div className="mt-0.5 text-[10px] opacity-80">{option.hint}</div>
                    </button>
                  )
                })}
              </div>
            </div>

            <button
              type="submit"
              disabled={submitting}
              className="btn-primary-glow mt-2 flex w-full items-center justify-center gap-2 rounded-xl py-3 text-sm font-semibold text-white transition disabled:opacity-60"
            >
              {submitting ? 'Creating account...' : 'Create Account'}
              <ArrowRight className="h-4 w-4" />
            </button>
          </form>

          <p className="mt-6 text-center text-xs text-slate-400">
            Already registered?{' '}
            <Link to="/login" className="font-medium text-cobalt-300 hover:text-cobalt-200">
              Sign in
            </Link>
          </p>
        </div>
      </div>
    </div>
  )
}
