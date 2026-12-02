import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { afterEach, describe, expect, it, vi } from 'vitest'
import App from '../App'
import { api } from '../lib/api'

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('RecruitX Phase 1 Frontend', () => {
  it('renders the hero landing page with brand and auth actions', () => {
    render(
      <MemoryRouter initialEntries={['/']}>
        <App />
      </MemoryRouter>,
    )

    expect(screen.getByText(/Hire the best/i)).toBeInTheDocument()
    expect(screen.getByText(/faster/i)).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /Log In/i })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: /Sign Up/i })).toBeInTheDocument()
    expect(screen.getByText(/HR Command Center/i)).toBeInTheDocument()
    expect(screen.getByText(/Recruiter Pipeline Hub/i)).toBeInTheDocument()
    expect(screen.getByText(/Candidate Portal/i)).toBeInTheDocument()
    expect(screen.getByText(/Platform Admin Console/i)).toBeInTheDocument()
  })

  it('redirects unauthenticated /dashboard/hr visits to login', async () => {
    render(
      <MemoryRouter initialEntries={['/dashboard/hr']}>
        <App />
      </MemoryRouter>,
    )

    expect(await screen.findByText(/Welcome back/i)).toBeInTheDocument()
  })

  it('lets the browser set the multipart content type for resume uploads', async () => {
    const fetchMock = vi.fn().mockResolvedValue(new Response('{}', { status: 200 }))
    vi.stubGlobal('fetch', fetchMock)
    const formData = new FormData()
    formData.append('file', new Blob(['resume']))

    await api.request('/candidates/test/resume', { method: 'POST', body: formData })

    const requestInit = fetchMock.mock.calls[0]?.[1] as RequestInit
    expect(new Headers(requestInit.headers).has('Content-Type')).toBe(false)
  })
})
