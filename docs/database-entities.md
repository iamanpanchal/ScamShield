# Database entities

The PostgreSQL schema is defined by the SQLAlchemy models in `backend/app/models/` and the Alembic migrations in `backend/alembic/versions/`.

| Entity | Current purpose |
| --- | --- |
| `users` | Login identity, role, activation status, and optional organization |
| `organizations` | Organization name and metadata |
| `job_requisitions` | Job description, status, skills, compensation, and creator |
| `candidates` | Candidate contact/profile details, skills, and optional resume path |
| `candidate_applications` | Link a candidate user to a job and track an application stage |
| `audit_logs` | Authentication and user-role change events |
| `research_tasks`, `research_sources`, `research_results`, `web_data_usage` | Research data storage models; no research API routes are currently registered |
| `match_results` | Match-score model exists in code but is not included in the current migrations |

Candidate profile records and candidate login users are separate tables. Applications link to a candidate user (`users.id`), not to a `candidates` profile record.
