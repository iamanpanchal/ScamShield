# AI agent scaffold

`ai_agents/` currently contains an abstract base contract and package directories for agent roles. It does not contain concrete model integrations, autonomous workflows, or live recruitment agents.

| Directory | Intended responsibility |
| --- | --- |
| `base/` | Shared agent interface and lifecycle hooks |
| `orchestrator/` | Coordinate recruitment workflows |
| `sourcing/` | Discover and rank candidate profiles |
| `screening/` | Parse resumes and extract screening signals |
| `interview/` | Structure screening and interview workflows |
| `evaluation/` | Produce rubric-aligned scorecards |
| `scheduling/` | Coordinate interview slots |
| `memory/` | Store workflow context |
| `tools/` | Safe, audited integrations |
| `prompts/` | Versioned prompt templates |
| `schemas/` | Typed inter-agent contracts |

These are intended responsibilities only. The folders are scaffolding until code is added.
