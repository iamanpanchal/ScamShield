export function RecruitXLogo({ compact = false }: { compact?: boolean }) {
  return (
    <div className="inline-flex items-center gap-2.5 select-none">
      <div className="relative flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-cobalt-400/25 via-cobalt-500/20 to-violet-500/25 ring-1 ring-white/15 shadow-glow-sm">
        <svg
          viewBox="0 0 24 24"
          className="h-4.5 w-4.5 text-cobalt-300"
          fill="none"
          stroke="currentColor"
          strokeWidth="2.1"
          strokeLinecap="round"
          strokeLinejoin="round"
        >
          <path d="M16 7a5 5 0 1 0 0 10c2.2 0 3.6-1.5 4.8-5" />
          <path d="M16.5 7.5 19.5 16.5" />
        </svg>
      </div>
      {!compact && (
        <span className="text-lg font-semibold tracking-tight text-white">
          Recruit<span className="text-cobalt-300">X</span>
        </span>
      )}
    </div>
  )
}
