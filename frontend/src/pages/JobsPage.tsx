import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Briefcase, Plus, Search, Trash2 } from 'lucide-react'
import { api, ApiError } from '../lib/api'
import { useAuth } from '../context/AuthContext'
import { DashboardLayout } from '../components/layout/DashboardLayout'

interface JobItem {
  id: string
  title: string
  department: string
  location: string
  status: string
  description: string
}

export function JobsPage() {
  const { user } = useAuth()
  const canManage = user?.role === 'hr' || user?.role === 'recruiter' || user?.role === 'admin'
  const [items, setItems] = useState<JobItem[]>([])
  const [q, setQ] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [title, setTitle] = useState('')
  const [department, setDepartment] = useState('')

  const load = useCallback(async (query: string) => {
    setLoading(true)
    setError(null)
    try {
      const res = await api.request<{ items: JobItem[] }>(`/jobs/?q=${encodeURIComponent(query)}`)
      setItems(res.items || [])
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to load jobs.')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => { void load('') }, [load])

  const create = async (event: FormEvent) => {
    event.preventDefault()
    setError(null)
    try {
      await api.request('/jobs/', { method: 'POST', body: JSON.stringify({ title, department }) })
      setTitle('')
      setDepartment('')
      await load(q)
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to create job.')
    }
  }

  const del = async (id: string) => {
    if (!window.confirm('Delete this job and its applications?')) return
    try {
      await api.request(`/jobs/${id}`, { method: 'DELETE' })
      await load(q)
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to delete job.')
    }
  }

  return (
    <DashboardLayout roleLabel={canManage ? 'Recruiting' : 'Candidate'} roleAccentClass="bg-cobalt-500/20 text-cobalt-300 border border-cobalt-400/30" navItems={[]} title="Open Requisitions" subtitle="Search and manage live job requisitions">
      <div className="space-y-5">
        <div className="glass-surface flex flex-col gap-3 rounded-2xl p-4 sm:flex-row">
          <div className="flex flex-1 items-center gap-2 rounded-xl border border-white/10 bg-navy-900/70 px-3">
            <Search className="h-4 w-4 text-slate-500" />
            <input value={q} onChange={e => setQ(e.target.value)} onKeyDown={e => e.key === 'Enter' && void load(q)} placeholder="Search by title or description" className="w-full bg-transparent py-2.5 text-sm text-white placeholder:text-slate-500 focus:outline-none" />
          </div>
          <button onClick={() => void load(q)} className="btn-primary-glow rounded-xl px-5 py-2.5 text-sm font-semibold text-white">Search</button>
        </div>
        {canManage && (
          <form onSubmit={create} className="glass-surface grid gap-3 rounded-2xl p-4 md:grid-cols-[1fr_1fr_auto]">
            <input required value={title} onChange={e => setTitle(e.target.value)} placeholder="Job title" className="rounded-xl border border-white/10 bg-navy-900/70 px-3 py-2.5 text-sm text-white placeholder:text-slate-500 focus:border-cobalt-400/60 focus:outline-none" />
            <input value={department} onChange={e => setDepartment(e.target.value)} placeholder="Department" className="rounded-xl border border-white/10 bg-navy-900/70 px-3 py-2.5 text-sm text-white placeholder:text-slate-500 focus:border-cobalt-400/60 focus:outline-none" />
            <button type="submit" className="inline-flex items-center justify-center gap-2 rounded-xl bg-emerald-500/20 px-4 py-2.5 text-sm font-semibold text-emerald-300 ring-1 ring-emerald-400/30"><Plus className="h-4 w-4" />Add Job</button>
          </form>
        )}
        {error && <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">{error}</div>}
        {loading ? <p className="px-2 text-sm text-slate-400">Loading jobs...</p> : (
          <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
            {items.map(j => (
              <article key={j.id} className="glass-surface rounded-2xl p-5">
                <div className="flex items-start justify-between gap-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-cobalt-500/15 text-cobalt-300"><Briefcase className="h-5 w-5" /></div>
                  {canManage && <button type="button" onClick={() => void del(j.id)} aria-label={`Delete ${j.title}`} className="rounded-lg p-2 text-slate-500 hover:bg-rose-500/10 hover:text-rose-300"><Trash2 className="h-4 w-4" /></button>}
                </div>
                <h2 className="mt-4 font-semibold text-white">{j.title}</h2>
                <p className="mt-1 text-xs text-slate-400">{j.department || 'General'} • {j.location || 'Remote'}</p>
                <p className="mt-3 line-clamp-2 text-sm leading-relaxed text-slate-400">{j.description || 'No description provided.'}</p>
                <span className="mt-4 inline-flex rounded-full border border-emerald-400/20 bg-emerald-500/10 px-2.5 py-1 text-xs text-emerald-300">{j.status}</span>
              </article>
            ))}
          </div>
        )}
        {!loading && items.length === 0 && <div className="glass-surface rounded-2xl px-5 py-10 text-center text-sm text-slate-400">No jobs found.</div>}
      </div>
    </DashboardLayout>
  )
}
