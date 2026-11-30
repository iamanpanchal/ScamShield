import { useEffect, useState } from 'react'
import { api } from '../lib/api'

export function CandidatesPage() {
  const [items, setItems] = useState<any[]>([])
  const [q, setQ] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')

  const load = async () => {
    setLoading(true); setError(null)
    try {
      const res: any = await api.request(`/candidates/?q=${encodeURIComponent(q)}`)
      setItems(res.items || [])
    } catch (e: any) { setError(e.message) } finally { setLoading(false) }
  }
  useEffect(() => { load() }, [])

  const create = async () => {
    if (!name || !email) return
    await api.request('/candidates/', { method: 'POST', body: JSON.stringify({ full_name: name, email }) })
    setName(''); setEmail(''); load()
  }
  const del = async (id: string) => {
    if (!confirm('Delete candidate?')) return
    await api.request(`/candidates/${id}`, { method: 'DELETE' })
    load()
  }

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">Candidates</h1>
      <div className="flex gap-2 mb-4">
        <input value={q} onChange={e=>setQ(e.target.value)} placeholder="Search" className="border px-3 py-2 rounded" />
        <button onClick={load} className="px-4 py-2 bg-blue-600 text-white rounded">Search</button>
      </div>
      <div className="flex gap-2 mb-4">
        <input value={name} onChange={e=>setName(e.target.value)} placeholder="Name" className="border px-3 py-2 rounded" />
        <input value={email} onChange={e=>setEmail(e.target.value)} placeholder="Email" className="border px-3 py-2 rounded" />
        <button onClick={create} className="px-4 py-2 bg-green-600 text-white rounded">Add</button>
      </div>
      {loading && <p>Loading...</p>}
      {error && <p className="text-red-500">{error}</p>}
      <ul className="space-y-2">
        {items.map((c:any) => (
          <li key={c.id} className="border p-3 rounded flex justify-between">
            <span>{c.full_name} ({c.email})</span>
            <button onClick={()=>del(c.id)} className="text-red-500">Delete</button>
          </li>
        ))}
      </ul>
      {items.length===0 && !loading && <p>No candidates.</p>}
    </div>
  )
}
