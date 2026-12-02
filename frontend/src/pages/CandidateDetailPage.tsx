import { useEffect, useMemo, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { ArrowLeft, BriefcaseBusiness, ChevronRight, FileText, Loader2, ShieldAlert, Sparkles, Upload } from 'lucide-react'
import { DashboardLayout } from '../components/layout/DashboardLayout'
import { useAuth } from '../context/AuthContext'
import { api, ApiError } from '../lib/api'

type Skill = { name: string; category: string | null; source: string; evidence: string | null; verification_status: string }
type Candidate = { id: string; full_name: string; email: string; location: string | null; summary: string | null; resume_available: boolean }
type Job = { id: string; title: string; department: string }
type MatchRow = { skill_name: string; requirement_type: string; status: string; evidence: string | null; source: string | null }
type Match = { job: Job; required: MatchRow[]; preferred: MatchRow[]; methodology: string }
type SkillAssessment = { skill_name: string; requirement_type: string; status: string; evidence: string | null; explanation: string }
type ResumeAnalysis = {
  job: Pick<Job, 'id' | 'title'>
  skills: Skill[]
  match_score: number | null
  score_label: string
  matched_skills: SkillAssessment[]
  missing_skills: SkillAssessment[]
  not_assessed_skills: Skill[]
  explanation: string
}

export function CandidateDetailPage() {
  const { candidateId } = useParams()
  const navigate = useNavigate()
  const { user } = useAuth()
  const [candidate, setCandidate] = useState<Candidate | null>(null)
  const [skills, setSkills] = useState<Skill[]>([])
  const [jobs, setJobs] = useState<Job[]>([])
  const [jobId, setJobId] = useState('')
  const [match, setMatch] = useState<Match | null>(null)
  const [resumeFile, setResumeFile] = useState<File | null>(null)
  const [analysis, setAnalysis] = useState<ResumeAnalysis | null>(null)
  const [analysisError, setAnalysisError] = useState<string | null>(null)
  const [analyzing, setAnalyzing] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const canAnalyzeResume = ['admin', 'hr', 'recruiter'].includes(user?.role ?? '')

  useEffect(() => {
    const id = candidateId
    if (!id) return
    let cancelled = false
    void (async () => {
      try {
        const [profile, visualization, jobList] = await Promise.all([
          api.request<Candidate>(`/candidates/${id}`),
          api.request<{ skills: Skill[] }>(`/candidates/${id}/skill-visualization`),
          api.request<{ items: Job[] }>('/jobs/?size=100'),
        ])
        if (cancelled) return
        setCandidate(profile)
        setSkills(visualization.skills)
        setJobs(jobList.items)
      } catch (e) {
        if (!cancelled) {
          setError(e instanceof ApiError ? e.message : 'Unable to load candidate profile.')
        }
      } finally {
        if (!cancelled) setLoading(false)
      }
    })()
    return () => { cancelled = true }
  }, [candidateId])

  async function handleResumeAnalysis() {
    if (!candidateId || !jobId) return
    setAnalyzing(true)
    setAnalysisError(null)
    try {
      if (resumeFile) {
        const formData = new FormData()
        formData.append('file', resumeFile)
        await api.request<{ resume_available: boolean }>(`/candidates/${candidateId}/resume`, {
          method: 'POST',
          body: formData,
        })
        setCandidate(current => current ? { ...current, resume_available: true } : current)
      }
      const result = await api.request<ResumeAnalysis>(
        `/candidates/${candidateId}/resume/analyze/${jobId}`,
        { method: 'POST' },
      )
      setAnalysis(result)
      setSkills(current => [
        ...current.filter(skill => skill.source.toLowerCase() !== 'resume'),
        ...result.skills,
      ])
      setResumeFile(null)
    } catch (e) {
      setAnalysisError(e instanceof ApiError ? e.message : 'Resume analysis failed. Please try again.')
    } finally {
      setAnalyzing(false)
    }
  }

  useEffect(() => {
    const id = candidateId
    if (!id || !jobId) return
    let cancelled = false
    void api.request<Match>(`/candidates/${id}/skill-match/${jobId}`).then(
      result => { if (!cancelled) setMatch(result) },
      error => {
        if (!cancelled) {
          setError(error instanceof ApiError ? error.message : 'Unable to compare skills.')
        }
      },
    )
    return () => { cancelled = true }
  }, [candidateId, jobId])

  const evidenceCount = useMemo(() => skills.filter(skill => skill.evidence).length, [skills])
  const verificationCount = skills.length - evidenceCount
  return <DashboardLayout roleLabel="Recruiting" roleAccentClass="bg-violet-500/20 text-violet-300 border border-violet-400/30" navItems={[]} title="Candidate profile" subtitle="Skills and job alignment">
    <div className="mx-auto max-w-[1440px] space-y-6">
      <button type="button" onClick={() => navigate(-1)} className="inline-flex items-center gap-2 rounded-lg px-2 py-1.5 text-sm text-slate-400 hover:bg-white/5 hover:text-white"><ArrowLeft className="h-4 w-4" />Back to candidates</button>
      {loading && <div className="glass-surface flex items-center gap-3 rounded-2xl p-8 text-slate-300"><Loader2 className="h-5 w-5 animate-spin" />Loading profile…</div>}
      {error && <div className="rounded-xl border border-rose-500/30 bg-rose-500/10 p-4 text-sm text-rose-200">{error}</div>}
      {candidate && <>
        <section className="glass-surface rounded-3xl p-6 sm:p-8"><div className="flex flex-col justify-between gap-5 sm:flex-row"><div><p className="text-xs font-semibold uppercase tracking-[.18em] text-cobalt-300">Candidate profile</p><h1 className="mt-2 text-3xl font-semibold text-white">{candidate.full_name}</h1><p className="mt-2 text-sm text-slate-400">{candidate.email}{candidate.location ? ` · ${candidate.location}` : ''}</p>{candidate.summary && <p className="mt-4 max-w-2xl text-sm leading-relaxed text-slate-300">{candidate.summary}</p>}</div><Link to="/candidates" className="inline-flex h-fit items-center gap-1 text-sm text-cobalt-300 hover:text-cobalt-200">Directory <ChevronRight className="h-4 w-4" /></Link></div></section>
        <section><div className="mb-4"><p className="text-xs font-semibold uppercase tracking-[.18em] text-cobalt-300">Skills & job alignment</p><h2 className="mt-1 text-2xl font-semibold text-white">Evidence, not assumptions.</h2></div><div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4"><Stat label="Extracted skills" value={skills.length} hint="Explicitly stored skills" /><Stat label="Evidence available" value={evidenceCount} hint="Linked source details" /><Stat label="Needs verification" value={verificationCount} hint="No evidence text recorded" /><Stat label="Assessment dimensions" value="—" hint="Not assessed" /></div></section>
        <section className="grid gap-5 xl:grid-cols-[.85fr_1.15fr]"><div className="glass-surface rounded-3xl p-6"><h2 className="font-semibold text-white">Skill radar</h2><div className="relative mx-auto mt-6 flex aspect-square max-w-[280px] items-center justify-center rounded-full border border-dashed border-cobalt-400/30"><div className="absolute inset-8 rounded-full border border-white/10" /><div className="absolute inset-16 rounded-full border border-white/10" /><ShieldAlert className="relative h-8 w-8 text-cobalt-300" /></div><p className="mt-5 text-center text-xs leading-relaxed text-slate-400">Not assessed. RecruitX only plots documented evaluation dimensions; profile skills and resumes do not create personality or proficiency scores.</p></div><div className="glass-surface rounded-3xl p-6"><div className="flex items-center gap-2"><BriefcaseBusiness className="h-5 w-5 text-violet-300" /><h2 className="font-semibold text-white">Compare with a job</h2></div><label className="mt-5 block text-xs text-slate-400" htmlFor="job-select">Select an open or saved job</label><select id="job-select" value={jobId} onChange={e => { setJobId(e.target.value); setMatch(null); setAnalysis(null); setError(null) }} className="mt-2 w-full rounded-xl border border-white/10 bg-navy-900 px-3 py-3 text-sm text-white outline-none focus:border-cobalt-400"><option value="">Choose a job…</option>{jobs.map(job => <option key={job.id} value={job.id}>{job.title} · {job.department}</option>)}</select>{!jobs.length && <p className="mt-3 text-sm text-slate-400">No jobs are available to compare yet.</p>}{match && jobId && <MatchBreakdown match={match} />}</div></section>
        {canAnalyzeResume && <section className="glass-surface rounded-3xl p-6">
          <div className="flex items-center gap-2"><Upload className="h-5 w-5 text-cobalt-300" /><h2 className="font-semibold text-white">Resume skill analysis</h2></div>
          <p className="mt-2 text-sm leading-relaxed text-slate-400">Choose a job and optionally upload a PDF. Resume text is sent to OpenAI to extract skills; only skill names and supporting quotes are saved. The result is evidence coverage, not a hiring recommendation.</p>
          <label className="mt-4 block text-xs text-slate-400" htmlFor="resume-file">Resume (PDF, max 5 MB)</label>
          <input id="resume-file" type="file" accept="application/pdf,.pdf" onChange={event => { setResumeFile(event.target.files?.[0] ?? null); setAnalysisError(null) }} className="mt-2 block w-full text-sm text-slate-300 file:mr-3 file:rounded-lg file:border-0 file:bg-white/10 file:px-3 file:py-2 file:text-sm file:text-white" />
          <button type="button" onClick={() => void handleResumeAnalysis()} disabled={analyzing || !jobId || (!resumeFile && !candidate.resume_available)} className="mt-4 inline-flex items-center gap-2 rounded-xl bg-cobalt-500 px-4 py-2.5 text-sm font-medium text-white hover:bg-cobalt-400 disabled:cursor-not-allowed disabled:opacity-50">
            {analyzing ? <><Loader2 className="h-4 w-4 animate-spin" />Analyzing…</> : 'Analyze resume for selected job'}
          </button>
          {!candidate.resume_available && !resumeFile && <p className="mt-2 text-xs text-slate-500">Upload a resume to enable analysis.</p>}
          {analysisError && <p role="alert" className="mt-3 text-sm text-rose-300">{analysisError}</p>}
          {analysis && <ResumeAnalysisBreakdown analysis={analysis} />}
        </section>}
        <section className="glass-surface rounded-3xl p-6"><div className="flex items-center gap-2"><Sparkles className="h-5 w-5 text-cobalt-300" /><h2 className="font-semibold text-white">Recorded skill evidence</h2></div>{skills.length ? <div className="mt-5 grid gap-3 md:grid-cols-2">{skills.map(skill => <article key={`${skill.name}-${skill.source}`} className="rounded-2xl border border-white/10 bg-navy-900/60 p-4"><div className="flex items-start justify-between gap-3"><div><h3 className="font-medium text-white">{skill.name}</h3><p className="mt-1 text-xs text-slate-500">{skill.category || 'Uncategorized'} · {skill.source}</p></div><Status value={skill.evidence ? 'demonstrated' : 'not_assessed'} /></div>{skill.evidence ? <div className="mt-4 rounded-xl bg-white/[.03] p-3 text-xs leading-relaxed text-slate-300"><FileText className="mr-1 inline h-3.5 w-3.5 text-cobalt-300" />{skill.evidence}</div> : <p className="mt-4 text-xs text-slate-500">No supporting evidence text is available in this record.</p>}</article>)}</div> : <div className="mt-5 rounded-2xl border border-dashed border-white/15 p-8 text-center text-sm text-slate-400">No skills have been recorded for this candidate yet.</div>}</section>
      </>}
    </div>
  </DashboardLayout>
}
function Stat({ label, value, hint }: { label: string; value: string | number; hint: string }) { return <article className="glass-surface rounded-2xl p-5"><p className="text-xs text-slate-400">{label}</p><p className="mt-3 text-3xl font-semibold text-white">{value}</p><p className="mt-1 text-xs text-slate-500">{hint}</p></article> }
function Status({ value }: { value: string }) { const pretty = value === 'matched' ? 'Matched' : value === 'not_demonstrated_in_available_data' ? 'Not demonstrated' : value === 'partially_evidenced' ? 'Partial evidence' : value === 'not_assessed' ? 'Not assessed' : 'Demonstrated'; const tone = value === 'matched' || value === 'demonstrated' ? 'text-emerald-300 bg-emerald-500/10' : value === 'partially_evidenced' ? 'text-amber-300 bg-amber-500/10' : 'text-slate-400 bg-white/5'; return <span className={`shrink-0 rounded-full px-2 py-1 text-[10px] font-medium ${tone}`}>{pretty}</span> }
function MatchBreakdown({ match }: { match: Match }) { const rows = [...match.required, ...match.preferred]; return <div className="mt-6"><p className="text-sm font-medium text-white">{match.job.title}</p><div className="mt-3 space-y-2">{rows.length ? rows.map(row => <div key={`${row.requirement_type}-${row.skill_name}`} className="rounded-xl border border-white/10 bg-navy-900/50 p-3"><div className="flex items-center justify-between gap-2"><span className="text-sm text-slate-200">{row.skill_name} <span className="text-[10px] uppercase text-slate-500">{row.requirement_type}</span></span><Status value={row.status} /></div>{row.evidence && <p className="mt-2 text-xs text-slate-400">{row.source}: {row.evidence}</p>}</div>) : <p className="text-sm text-slate-400">This job has no recorded skill requirements.</p>}</div><p className="mt-4 text-xs leading-relaxed text-slate-500">{match.methodology}</p></div> }
function ResumeAnalysisBreakdown({ analysis }: { analysis: ResumeAnalysis }) {
  const assessments = [...analysis.matched_skills, ...analysis.missing_skills]
  return <div className="mt-6 border-t border-white/10 pt-5">
    <div className="flex flex-wrap items-baseline justify-between gap-2">
      <h3 className="font-medium text-white">{analysis.job.title}</h3>
      <p className="text-sm text-cobalt-200">{analysis.match_score === null ? 'Not assessed' : `${analysis.match_score}% ${analysis.score_label}`}</p>
    </div>
    <p className="mt-2 text-xs leading-relaxed text-slate-400">{analysis.explanation}</p>
    {assessments.length > 0 && <div className="mt-4 space-y-2">{assessments.map(item => <article key={`${item.requirement_type}-${item.skill_name}`} className="rounded-xl border border-white/10 bg-navy-900/50 p-3">
      <div className="flex items-center justify-between gap-2"><span className="text-sm text-slate-200">{item.skill_name} <span className="text-[10px] uppercase text-slate-500">{item.requirement_type}</span></span><Status value={item.status} /></div>
      {item.evidence && <p className="mt-2 text-xs text-slate-300">“{item.evidence}”</p>}
      {item.status === 'not_assessed' && <p className="mt-2 text-xs text-slate-500">{item.explanation}</p>}
    </article>)}</div>}
    {analysis.not_assessed_skills.length > 0 && <p className="mt-3 text-xs text-slate-500">Skills without a verifiable quote are marked not assessed.</p>}
  </div>
}
