import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Plus, Trash2 } from 'lucide-react'
import { api, ApiError } from '../lib/api'
import { useAuth } from '../context/AuthContext'
import { DashboardLayout } from '../components/layout/DashboardLayout'
import type { User } from '../types/auth'

interface JobItem { id: string; title: string }
interface ApplicationItem { id: string; job_id: string; candidate_id: string; stage: string }

const STAGES = ['applied', 'ai_screening', 'interview', 'offer', 'hired', 'rejected']

export function ApplicationsPage() {
  const { user } = useAuth()
  const canManage = user?.role === 'recruiter' || user?.role === 'hr' || user?.role === 'admin'
  const [items, setItems] = useState<ApplicationItem[]>([])
  const [jobs, setJobs] = useState<JobItem[]>([])
  const [candidates, setCandidates] = useState<User[]>([])
  const [jobId, setJobId] = useState('')
  const [candidateId, setCandidateId] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const load = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const [applications, jobData] = await Promise.all([
        api.request<ApplicationItem[]>('/applications/'),
        api.request<{ items: JobItem[] }>('/jobs/?size=100'),
      ])
      setItems(Array.isArray(applications) ? applications : [])
      setJobs(jobData.items || [])
      if (canManage) {
        const users = await api.listUsers()
        setCandidates(users.filter(candidate => candidate.role === 'candidate'))
      }
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to load applications.')
    } finally {
      setLoading(false)
    }
  }, [canManage])

  useEffect(() => { void load() }, [load])

  const create = async (event: FormEvent) => {
    event.preventDefault()
    setError(null)
    try {
      await api.request('/applications/', { method: 'POST', body: JSON.stringify({ job_id: jobId, candidate_id: candidateId }) })
      setJobId('')
      setCandidateId('')
      await load()
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to create application.')
    }
  }

  const updateStage = async (id: string, stage: string) => {
    setError(null)
    try {
      await api.request(`/applications/${id}`, { method: 'PATCH', body: JSON.stringify({ stage }) })
      await load()
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to update stage.')
    }
  }

  const del = async (id: string) => {
    if (!window.confirm('Delete this application?')) return
    try {
      await api.request(`/applications/${id}`, { method: 'DELETE' })
      await load()
    } catch (e) {
      setError(e instanceof ApiError ? e.message : 'Unable to delete application.')
    }
  }

  const jobName = (id: string) => jobs.find(job => job.id === id)?.title || id
  const candidateName = (id: string) => candidates.find(candidate => candidate.id === id)?.full_name || id

  return (
    <DashboardLayout roleLabel={canManage ? 'Recruiting' : 'Candidate'} roleAccentClass="bg-sky-500/20 text-sky-300 border border-sky-400/30" navItems={[]} title="Applications" subtitle="Create and track candidate application stages">
      <div className="space-y-5">
        {canManage && (
          <form onSubmit={create} className="glass-surface grid gap-3 rounded-2xl p-4 md:grid-cols-[1fr_1fr_auto]">
            <select required value={jobId} onChange={e => setJobId(e.target.value)} className="rounded-xl border border-white/10 bg-navy-900 px-3 py-2.5 text-sm text-white focus:border-cobalt-400/60 focus:outline-none">
              <option value="">Select job</option>
              {jobs.map(job => <option key={job.id} value={job.id}>{job.title}</option>)}
            </select>
            <select required value={candidateId} onChange={e => setCandidateId(e.target.value)} className="rounded-xl border border-white/10 bg-navy-900 px-3 py-2.5 text-sm text-white focus:border-cobalt-400/60 focus:outline-none">
              <option value="">Select candidate user</option>
              {candidates.map(candidate => <option key={candidate.id} value={candidate.id}>{candidate.full_name}</option>)}
            </select>
            <button type="submit" className="inline-flex items-center justify-center gap-2 rounded-xl bg-emerald-500/20 px-4 py-2.5 text-sm font-semibold text-emerald-300 ring-1 ring-emerald-400/30"><Plus className="h-4 w-4" />Add Application</button>
          </form>
        )}
        {error && <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">{error}</div>}
        {loading ? <p className="px-2 text-sm text-slate-400">Loading applications...</p> : (
          <div className="overflow-x-auto">
            <table className="glass-surface w-full min-w-[720px] border-separate border-spacing-0 rounded-2xl text-left">
              <thead><tr className="text-xs uppercase tracking-wider text-slate-500"><th className="px-5 py-4">Candidate</th><th className="px-5 py-4">Job</th><th className="px-5 py-4">Stage</th>{canManage && <th className="px-5 py-4 text-right">Action</th>}</tr></thead>
              <tbody>
                {items.map(application => (
                  <tr key={application.id} className="border-t border-white/10 text-sm text-slate-300">
                    <td className="px-5 py-4 font-medium text-white">{candidateName(application.candidate_id)}</td>
                    <td className="px-5 py-4">{jobName(application.job_id)}</td>
                    <td className="px-5 py-4">
                      {canManage ? <select value={application.stage} onChange={e => void updateStage(application.id, e.target.value)} className="rounded-lg border border-white/10 bg-navy-900 px-3 py-2 text-xs text-white">{STAGES.map(stage => <option key={stage} value={stage}>{stage.replace('_', ' ')}</option>)}</select> : <span className="rounded-full border border-cobalt-400/20 bg-cobalt-500/10 px-2.5 py-1 text-xs text-cobalt-300">{application.stage}</span>}
                    </td>
                    {canManage && <td className="px-5 py-4 text-right"><button type="button" onClick={() => void del(application.id)} aria-label="Delete application" className="rounded-lg p-2 text-slate-500 hover:bg-rose-500/10 hover:text-rose-300"><Trash2 className="h-4 w-4" /></button></td>}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {!loading && items.length === 0 && <div className="glass-surface rounded-2xl px-5 py-10 text-center text-sm text-slate-400">No applications found.</div>}
      </div>
    </DashboardLayout>
  )
}
