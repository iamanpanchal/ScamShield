import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { ChevronRight, Plus, Search, Trash2, UserRound } from 'lucide-react'
import { Link } from 'react-router-dom'
import { api, ApiError } from '../lib/api'
import { DashboardLayout } from '../components/layout/DashboardLayout'

interface CandidateItem {
  id: string
  full_name: string
  email: string
  status: string
  location: string | null
}

export function CandidatesPage() {
  const [items, setItems] = useState<CandidateItem[]>([])
  const [q, setQ] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')

  const load = useCallback(async (query: string) => {
    setLoading(true)
    setError(null)
    try {
      const res = await api.request<{ items: CandidateItem[] }>(`/candidates/?q=${encodeURIComponent(query)}`)
      setItems(res.items || [])
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to load candidates.')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => { void load('') }, [load])

  const create = async (event: FormEvent) => {
    event.preventDefault()
    setError(null)
    try {
      await api.request('/candidates/', { method: 'POST', body: JSON.stringify({ full_name: name, email }) })
      setName('')
      setEmail('')
      await load(q)
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to create candidate.')
    }
  }

  const del = async (id: string) => {
    if (!window.confirm('Delete this candidate profile?')) return
    try {
      await api.request(`/candidates/${id}`, { method: 'DELETE' })
      await load(q)
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to delete candidate.')
    }
  }

  return (
    <DashboardLayout roleLabel="Recruiting" roleAccentClass="bg-violet-500/20 text-violet-300 border border-violet-400/30" navItems={[]} title="Candidate Directory" subtitle="Search candidate profiles and manage sourcing records">
      <div className="space-y-5">
        <div className="glass-surface flex flex-col gap-3 rounded-2xl p-4 sm:flex-row">
          <div className="flex flex-1 items-center gap-2 rounded-xl border border-white/10 bg-navy-900/70 px-3">
            <Search className="h-4 w-4 text-slate-500" />
            <input value={q} onChange={e => setQ(e.target.value)} onKeyDown={e => e.key === 'Enter' && void load(q)} placeholder="Search name or email" className="w-full bg-transparent py-2.5 text-sm text-white placeholder:text-slate-500 focus:outline-none" />
          </div>
          <button onClick={() => void load(q)} className="btn-primary-glow rounded-xl px-5 py-2.5 text-sm font-semibold text-white">Search</button>
        </div>
        <form onSubmit={create} className="glass-surface grid gap-3 rounded-2xl p-4 md:grid-cols-[1fr_1fr_auto]">
          <input required value={name} onChange={e => setName(e.target.value)} placeholder="Candidate name" className="rounded-xl border border-white/10 bg-navy-900/70 px-3 py-2.5 text-sm text-white placeholder:text-slate-500 focus:border-cobalt-400/60 focus:outline-none" />
          <input required type="email" value={email} onChange={e => setEmail(e.target.value)} placeholder="Email address" className="rounded-xl border border-white/10 bg-navy-900/70 px-3 py-2.5 text-sm text-white placeholder:text-slate-500 focus:border-cobalt-400/60 focus:outline-none" />
          <button type="submit" className="inline-flex items-center justify-center gap-2 rounded-xl bg-emerald-500/20 px-4 py-2.5 text-sm font-semibold text-emerald-300 ring-1 ring-emerald-400/30"><Plus className="h-4 w-4" />Add Candidate</button>
        </form>
        {error && <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">{error}</div>}
        {loading ? <p className="px-2 text-sm text-slate-400">Loading candidates...</p> : (
          <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
            {items.map(c => (
              <article key={c.id} className="glass-surface rounded-2xl p-5">
                <div className="flex items-start justify-between">
                  <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-violet-500/15 text-violet-300"><UserRound className="h-5 w-5" /></div>
                  <button type="button" onClick={() => void del(c.id)} aria-label={`Delete ${c.full_name}`} className="rounded-lg p-2 text-slate-500 hover:bg-rose-500/10 hover:text-rose-300"><Trash2 className="h-4 w-4" /></button>
                </div>
                <h2 className="mt-4 font-semibold text-white">{c.full_name}</h2>
                <p className="mt-1 text-sm text-slate-400">{c.email}</p>
                <div className="mt-4 flex items-center justify-between text-xs">
                  <span className="text-slate-500">{c.location || 'Location not set'}</span>
                  <span className="rounded-full border border-cobalt-400/20 bg-cobalt-500/10 px-2.5 py-1 text-cobalt-300">{c.status}</span>
                </div>
                <Link to={`/candidates/${c.id}`} className="mt-4 inline-flex items-center gap-1 text-xs font-medium text-cobalt-300 hover:text-cobalt-200">View skills & alignment <ChevronRight className="h-3.5 w-3.5" /></Link>
              </article>
            ))}
          </div>
        )}
        {!loading && items.length === 0 && <div className="glass-surface rounded-2xl px-5 py-10 text-center text-sm text-slate-400">No candidates found.</div>}
      </div>
    </DashboardLayout>
  )
}
