# RecruitX AI Agent System (Phase 2+ Scaffold)

This directory defines the modular folder structure and base contracts for RecruitX's multi-agent autonomous recruitment engine.

> **Phase 1 Scope:** Only the package structure, agent boundary contracts, and documentation are created here. Concrete LLM integrations, tool execution, and autonomous workflows will be implemented in Phase 2+.

## Planned Modules

- `base/` — Shared abstract `BaseAgent` interface and lifecycle hooks.
- `orchestrator/` — Coordinates end-to-end hiring workflows across specialized agents.
- `sourcing/` — Discovers and ranks candidate profiles against job requisitions.
- `screening/` — Parses resumes, extracts structured signals, and runs eligibility checks.
- `interview/` — Conducts structured AI screening and technical/behavioral interviews.
- `evaluation/` — Produces rubric-aligned scorecards and hiring recommendations.
- `scheduling/` — Coordinates interview slots and candidate communications.
- `memory/` — Manages per-requisition workflow context and candidate interaction state.
- `tools/` — Safe, audited tool wrappers (ATS database queries, notifications, calendar).
- `prompts/` — Versioned prompt templates for each specialized agent.
- `schemas/` — Typed Pydantic contracts for inter-agent messages and outputs.
