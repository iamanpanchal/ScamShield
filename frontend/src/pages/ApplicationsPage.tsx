import { useEffect, useState } from 'react'
import { api } from '../lib/api'

export function ApplicationsPage() {
  const [items, setItems] = useState<any[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [jobId, setJobId] = useState('')
  const [candidateId, setCandidateId] = useState('')

  const load = async () => {
    setLoading(true); setError(null)
    try {
      const res: any = await api.request('/applications/')
      setItems(Array.isArray(res) ? res : res.items || [])
    } catch (e: any) { setError(e.message) } finally { setLoading(false) }
  }
  useEffect(() => { load() }, [])

  const create = async () => {
    if (!jobId || !candidateId) return
    try {
      await api.request('/applications/', { method: 'POST', body: JSON.stringify({ job_id: jobId, candidate_id: candidateId }) })
      setJobId(''); setCandidateId(''); load()
    } catch (e: any) { setError(e.message) }
  }
  const stage = async (id: string, s: string) => {
    await api.request(`/applications/${id}`, { method: 'PATCH', body: JSON.stringify({ stage: s }) })
    load()
  }

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">Applications</h1>
      <div className="flex gap-2 mb-4">
        <input value={jobId} onChange={e=>setJobId(e.target.value)} placeholder="Job ID" className="border px-3 py-2 rounded" />
        <input value={candidateId} onChange={e=>setCandidateId(e.target.value)} placeholder="Candidate ID" className="border px-3 py-2 rounded" />
        <button onClick={create} className="px-4 py-2 bg-green-600 text-white rounded">Add Application</button>
      </div>
      {loading && <p>Loading...</p>}
      {error && <p className="text-red-500">{error}</p>}
      <ul className="space-y-2">
        {items.map((a:any) => (
          <li key={a.id} className="border p-3 rounded flex justify-between items-center">
            <span>{a.candidate_id} → {a.job_id} ({a.stage})</span>
            <select value={a.stage} onChange={e=>stage(a.id,e.target.value)} className="border rounded px-2 py-1">
              {['applied','ai_screening','interview','offer','hired','rejected'].map(s=>(<option key={s} value={s}>{s}</option>))}
            </select>
          </li>
        ))}
      </ul>
      {items.length===0 && !loading && <p>No applications.</p>}
    </div>
  )
}
