import { useEffect, useState } from 'react'
import { api } from '../lib/api'

export function JobsPage() {
  const [items, setItems] = useState<any[]>([])
  const [q, setQ] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [title, setTitle] = useState('')
  const [department, setDepartment] = useState('')

  const load = async () => {
    setLoading(true); setError(null)
    try {
      const res: any = await api.request(`/jobs/?q=${encodeURIComponent(q)}`)
      setItems(res.items || [])
    } catch (e: any) { setError(e.message) } finally { setLoading(false) }
  }
  useEffect(() => { load() }, [])

  const create = async () => {
    if (!title) return
    await api.request('/jobs/', { method: 'POST', body: JSON.stringify({ title, department }) })
    setTitle(''); setDepartment(''); load()
  }
  const del = async (id: string) => {
    if (!confirm('Delete job?')) return
    await api.request(`/jobs/${id}`, { method: 'DELETE' })
    load()
  }

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">Jobs</h1>
      <div className="flex gap-2 mb-4">
        <input value={q} onChange={e=>setQ(e.target.value)} placeholder="Search" className="border px-3 py-2 rounded" />
        <button onClick={load} className="px-4 py-2 bg-blue-600 text-white rounded">Search</button>
      </div>
      <div className="flex gap-2 mb-4">
        <input value={title} onChange={e=>setTitle(e.target.value)} placeholder="Title" className="border px-3 py-2 rounded" />
        <input value={department} onChange={e=>setDepartment(e.target.value)} placeholder="Department" className="border px-3 py-2 rounded" />
        <button onClick={create} className="px-4 py-2 bg-green-600 text-white rounded">Add Job</button>
      </div>
      {loading && <p>Loading...</p>}
      {error && <p className="text-red-500">{error}</p>}
      <ul className="space-y-2">
        {items.map((j:any) => (
          <li key={j.id} className="border p-3 rounded flex justify-between">
            <span>{j.title} ({j.department}) - {j.status}</span>
            <button onClick={()=>del(j.id)} className="text-red-500">Delete</button>
          </li>
        ))}
      </ul>
      {items.length===0 && !loading && <p>No jobs.</p>}
    </div>
  )
}
