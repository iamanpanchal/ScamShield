# RecruitX — Windows Local Running Guide

## Prerequisites
- Node.js + npm
- Python 3.12
- PostgreSQL (service running)
- No Docker required

## 1. Database
Ensure PostgreSQL service is running and database exists:
```
psql -U postgres -c "CREATE DATABASE recruitx_db;"
psql -U postgres -c "CREATE DATABASE recruitx_test_db;"
```
Set password to `1234` or update `.env`.

## 2. Environment
Root `.env` already configured. Backend reads `D:\Hackathons\Homingo Hackathon\RecruitX\.env`.

## 3. Backend (Terminal 1)
```powershell
cd "D:\Hackathons\Homingo Hackathon\RecruitX\backend"
.\.venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```
Swagger: http://localhost:8000/docs

## 4. Frontend (Terminal 2)
```powershell
cd "D:\Hackathons\Homingo Hackathon\RecruitX\frontend"
npm install
npm run dev
```
App: http://localhost:5173

## 5. Tests
```powershell
cd "D:\Hackathons\Homingo Hackathon\RecruitX\backend"
.\.venv\Scripts\pytest -q
```

## Every-time commands
Terminal 1:
```
cd "D:\Hackathons\Homingo Hackathon\RecruitX\backend"; .\.venv\Scripts\activate; uvicorn app.main:app --reload --port 8000
```
Terminal 2:
```
cd "D:\Hackathons\Homingo Hackathon\RecruitX\frontend"; npm run dev
```
