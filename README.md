# RecruitX

[![Backend](https://img.shields.io/badge/backend-FastAPI-009688?logo=fastapi&logoColor=white)](backend/)
[![Frontend](https://img.shields.io/badge/frontend-React%20%2B%20Vite-646CFF?logo=vite&logoColor=white)](frontend/)
[![Database](https://img.shields.io/badge/database-PostgreSQL-4169E1?logo=postgresql&logoColor=white)](backend/alembic/)

RecruitX is a recruitment workflow prototype built with FastAPI, PostgreSQL, and React. It provides account registration and login, role-based dashboards, and basic job, candidate, and application management. Its AI agent folders are scaffolding, not active autonomous agents.

## What works today

| Status | Features |
| --- | --- |
| Done | JWT registration/login/refresh, admin-managed roles, protected dashboards, job and candidate records, application tracking, and staff-initiated PDF resume parsing with quote-checked skills and required-skill evidence coverage. |
| In progress | Broader recruitment workflow foundation. Resume analysis sends extracted PDF text to OpenAI when configured and supports human review; it does not rank candidate suitability or make hiring decisions. |
| Planned | Candidate sourcing, interview workflows, scheduling, and deeper integrations. |

For details on scope and data models, see [the original problem statement](docs/problem-statement.md), [AI-agent scaffold](docs/ai-agents.md), and [database entities](docs/database-entities.md).

## Demo

Screenshots will be added to [`docs/screenshots/`](docs/screenshots/). The API documentation is available at `http://localhost:8000/docs` after starting the backend.

## Run locally

See the [Windows local running guide](RUNNING_GUIDE.md) for the full setup. It covers PostgreSQL, backend environment and migrations, and the Vite frontend.

To start the PostgreSQL, backend, and frontend containers together, copy `.env.example` to `.env`, set `SECRET_KEY` and `POSTGRES_PASSWORD`, then run:

```powershell
docker compose up --build
```

Open `http://localhost:8080`. Create the first admin with `docker compose exec backend python -m app.seed --email admin@example.com`; it prompts for the password.

## Project layout

```text
RecruitX/
├── ai_agents/          # Agent interfaces and scaffold packages
├── backend/
│   ├── alembic/        # Database migrations
│   ├── app/
│   │   ├── api/v1/     # FastAPI route handlers
│   │   ├── core/       # Configuration, DB, auth and RBAC
│   │   ├── models/     # SQLAlchemy entities
│   │   ├── schemas/    # Pydantic API schemas
│   │   └── services/  # External service integrations
│   └── tests/          # Pytest API tests
├── docs/               # Project and data-model documentation
└── frontend/
    └── src/            # React pages, components and API client
```

## License

RecruitX is licensed under the [MIT License](LICENSE).
