# Run RecruitX on Windows

## Prerequisites

- Python 3.12
- Node.js and npm
- PostgreSQL, with `psql` available in PowerShell

## 1. Configure the environment

From the repository root, copy the example and edit the database credentials and JWT key:

```powershell
Copy-Item .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Put the generated value in `SECRET_KEY`. Set `DATABASE_URL` and `TEST_DATABASE_URL` to PostgreSQL URLs for separate `recruitx_db` and `recruitx_test_db` databases. Set `OPENAI_API_KEY` in this backend environment to enable staff-initiated resume analysis; the key is never used by the frontend. Do not commit `.env`.

Create both databases (replace the database username if needed):

```powershell
psql -U postgres -c "CREATE DATABASE recruitx_db;"
psql -U postgres -c "CREATE DATABASE recruitx_test_db;"
```

## 2. Install and start the backend

Run these commands from the repository root:

```powershell
Set-Location backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m app.seed --email admin@example.com
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

The seed command prompts for the first admin password. Use admin user management to provision HR and Recruiter roles; public registration creates candidate accounts only. The API is at `http://localhost:8000`; interactive API documentation is at `http://localhost:8000/docs`. Keep this terminal running.

## 3. Install and start the frontend

In a second PowerShell window, from the repository root:

```powershell
Set-Location frontend
npm install
npm run dev
```

Open the Vite URL printed in the terminal (normally `http://localhost:5173`). The frontend uses `http://localhost:8000/api/v1` by default. To change it, copy `frontend/.env.example` to `frontend/.env` and set `VITE_API_BASE_URL`.

## 4. Run tests

Use the isolated `TEST_DATABASE_URL` configured in the root `.env`:

```powershell
Set-Location backend
.\.venv\Scripts\python.exe -m pytest -q
```

Frontend tests and production build:

```powershell
Set-Location frontend
npm test
npm run build
```

## Docker Compose

Docker Desktop is an alternative to the local PostgreSQL/backend setup. From the repository root, copy `.env.example` to `.env`, set `SECRET_KEY` and a URL-safe `POSTGRES_PASSWORD`, and run:

```powershell
docker compose up --build
```

The app is at `http://localhost:8080` and API docs are at `http://localhost:8000/docs`. The backend applies Alembic migrations during startup. Run `docker compose exec backend python -m app.seed --email admin@example.com` to create the first admin; the command securely prompts for the password.
