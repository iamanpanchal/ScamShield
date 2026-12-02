# RecruitX — Autonomous AI Recruitment Platform

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/RecruitX-AI%20Recruitment-6366F1?style=for-the-badge](https://img.shields.io/badge/RecruitX-AI%20Recruitment-6366F1?style=for-the-badge)" alt="RecruitX"/>
&#x20; \<img src="[https://img.shields.io/badge/Status-Active%20Development-blue?style=for-the-badge](https://img.shields.io/badge/Status-Active%20Development-blue?style=for-the-badge)" alt="Project Status"/>
&#x20; \<img src="[https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)" alt="FastAPI"/>
&#x20; \<img src="[https://img.shields.io/badge/React-Vite-646CFF?style=for-the-badge&logo=react&logoColor=white](https://img.shields.io/badge/React-Vite-646CFF?style=for-the-badge\&logo=react\&logoColor=white)" alt="React"/>
&#x20; \<img src="[https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white](https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=for-the-badge\&logo=postgresql\&logoColor=white)" alt="PostgreSQL"/>
\</p>

\<p align="center">   \<strong>Hire Smarter. Discover Better. Build Stronger Teams.\</strong> \</p>

\<p align="center">   RecruitX is an AI-powered autonomous recruitment platform designed to transform traditional hiring into an intelligent, automated, explainable, and human-supervised recruitment workflow. \</p>

---

## 1. Project Overview

**RecruitX** is an Autonomous AI Recruitment Platform that aims to simplify and automate the recruitment lifecycle using multiple specialized AI agents.

Traditional recruitment involves several repetitive and time-consuming activities, including searching for candidates, reviewing resumes, comparing qualifications, screening applicants, coordinating interviews, and evaluating candidate suitability.

RecruitX addresses these challenges through a centralized recruitment platform supported by an intelligent multi-agent architecture.

Instead of relying entirely on manual recruitment processes, RecruitX uses specialized AI agents to assist recruiters at different stages of hiring.

The platform aims to:

- Discover relevant candidates.
- Analyze resumes and candidate profiles.
- Match candidates with job requirements.
- Identify relevant skills and skill gaps.
- Assist with candidate screening.
- Support structured interviews and assessments.
- Coordinate interview scheduling.
- Generate evidence-based candidate evaluations.
- Provide recruitment analytics.
- Keep recruiters in control of final hiring decisions.

RecruitX is designed as an AI-powered recruitment workspace for companies, HR teams, recruiters, and candidates.

## 2. Problem Statement

### The Problem: Traditional Recruitment Is Slow, Fragmented, and Resource-Intensive

Recruitment teams face several challenges when trying to identify and hire the right candidates.

**1. Time-consuming candidate sourcing**

Recruiters manually search across job portals, professional networks, company websites, and other platforms to identify potential candidates.

Finding relevant candidates for a specific position can consume significant time and resources.

**2. Manual resume screening**

Recruiters receive large numbers of resumes and must manually inspect qualifications, technical skills, work experience, education, and project history.

This process becomes difficult to scale and may lead to inconsistent evaluations.

**3. Inefficient candidate-job matching**

Matching a candidate with a job requires comparing multiple factors:

- Required technical skills.
- Preferred skills.
- Relevant experience.
- Educational background.
- Projects.
- Job-specific qualifications.

Manual comparison can be inconsistent and may overlook relevant candidates.

**4. Fragmented recruitment workflows**

Recruitment activities are often spread across multiple tools:

- Candidate databases.
- Job portals.
- Spreadsheets.
- Email.
- Scheduling tools.
- Interview platforms.
- Assessment systems.

Managing these disconnected workflows creates operational overhead.

**5. Interview coordination difficulties**

Recruiters must coordinate candidate availability, interviewer schedules, meeting details, and follow-up communications.

This creates additional administrative work.

**6. Lack of transparent candidate evaluation**

Recruiters need understandable evidence to evaluate candidates.

A simple match score is not enough. They need to understand why a candidate matches a role, which skills are demonstrated, and which requirements need further verification.

**7. Limited recruitment insights**

Without centralized analytics, organizations may struggle to understand recruitment performance, application progress, bottlenecks, and hiring efficiency.

### Core Problem

How can we build an intelligent recruitment platform that uses autonomous AI agents to reduce repetitive recruitment work, improve candidate discovery and evaluation, coordinate hiring workflows, and provide explainable insights while keeping humans responsible for important hiring decisions?

---

## 3. Proposed Solution

RecruitX proposes a centralized AI-powered recruitment system built around a modular multi-agent architecture.

Each AI agent is responsible for a specific recruitment task.

A central Orchestrator coordinates these agents and manages the overall recruitment workflow.

### How RecruitX Solves the Problem

| Recruitment Challenge              | RecruitX Solution                        |
| ---------------------------------- | ---------------------------------------- |
| Manual candidate sourcing          | AI-assisted Talent Sourcing Agent        |
| Time-consuming resume screening    | Resume Parsing and Screening Agent       |
| Difficult candidate-job comparison | AI Candidate Matching Engine             |
| Manual candidate evaluation        | Evidence-based Evaluation Agent          |
| Interview coordination             | Scheduling Agent                         |
| Fragmented recruitment activities  | Centralized Recruitment Workspace        |
| Limited candidate insights         | Candidate Skill Visualization            |
| Lack of recruitment visibility     | Analytics and Reporting                  |
| Manual research                    | Olostep-powered Web Research integration |

The goal is to transform recruitment from a collection of disconnected manual tasks into a coordinated, intelligent workflow.

---

## 4. Project Objectives

The main objectives of RecruitX are:

1. Automate repetitive recruitment activities using specialized AI agents.
2. Improve candidate discovery and sourcing.
3. Reduce manual resume screening effort.
4. Provide explainable candidate-job matching.
5. Visualize candidate skills and relevant evidence.
6. Organize jobs, candidates, and applications in one workspace.
7. Support structured candidate assessments and interviews.
8. Simplify interview scheduling and communication.
9. Provide recruitment analytics and operational insights.
10. Maintain human supervision for important hiring decisions.
11. Build a modular and scalable multi-agent architecture.
12. Integrate external web research capabilities through Olostep where permitted.

---

## 5. Key Features

### 5.1 Candidate Management

A centralized candidate management system.

Features:

- Candidate registration.
- Candidate profiles.
- Contact information.
- Education details.
- Work experience.
- Technical skills.
- Professional summary.
- Resume upload.
- Resume download.
- Candidate search.
- Candidate filtering.
- Candidate pagination.
- Candidate profile management.

### 5.2 Job Management

A centralized workspace for creating and managing job openings.

Features:

- Create job openings.
- Edit job descriptions.
- Job requirements.
- Required skills.
- Preferred skills.
- Experience requirements.
- Salary information.
- Employment type.
- Work location.
- Job status.
- Search and filtering.
- Job pagination.

### 5.3 Application Management

Manage candidate applications throughout the recruitment lifecycle.

Proposed application stages:

1. Applied.
2. Screening.
3. Assessment.
4. Interview.
5. Offer.
6. Hired.
7. Rejected.

Features:

- Candidate-job association.
- Application tracking.
- Duplicate application prevention.
- Application status updates.
- Stage management.
- Application history where implemented.
- Recruiter review.

### 5.4 AI Candidate Matching

The AI Candidate Matching Engine aims to compare candidate profiles with job requirements.

Matching factors may include:

- Required skills.
- Preferred skills.
- Relevant experience.
- Educational relevance.
- Projects.
- Resume evidence.
- Job description relevance.

Expected output:

- Candidate-job compatibility score.
- Demonstrated skills.
- Partially evidenced skills.
- Skills not demonstrated in available data.
- Relevant experience.
- Candidate strengths.
- Areas requiring verification.
- Explainable matching summary.

Matching scores are decision-support information, not definitive hiring decisions.

### 5.5 Candidate Skill Visualization

RecruitX aims to provide recruiters with a visual understanding of candidate skills.

Planned visual components:

- Skill radar chart.
- Skill progress bars.
- Skill categories.
- Required skill comparison.
- Preferred skill comparison.
- Skill evidence.
- Project-related skills.
- Assessment evidence.
- Skill gaps.
- Job-specific skill alignment.

The visualization should use actual candidate data and documented evidence.

Unavailable information should be shown as not assessed rather than assigned fabricated scores.

### 5.6 Resume Intelligence

The planned Resume Intelligence workflow will help extract structured information from uploaded resumes.

Potential capabilities:

- PDF resume processing.
- Candidate information extraction.
- Skill extraction.
- Education extraction.
- Experience extraction.
- Project identification.
- Structured candidate profile generation.
- Resume evidence references.

Extracted information should be reviewable and correctable.

### 5.7 AI Agent Engine

RecruitX is designed around specialized agents that collaborate through a central Orchestrator.

The proposed agents are described in detail below.

### 5.8 Recruitment Analytics

Planned analytics capabilities:

- Total candidates.
- Active job openings.
- Total applications.
- Applications by stage.
- Candidate-job matching statistics.
- Recruitment pipeline overview.
- Interview statistics.
- Recruitment activity.
- Hiring performance indicators.

Analytics should be calculated from actual database records.

---

## 6. Multi-Agent AI Architecture

RecruitX follows a modular multi-agent architecture.

The Orchestrator coordinates specialized agents and manages the execution of recruitment workflows.

### Architecture Overview

```text
                    RECRUITX PLATFORM
                           |
                           |
                    AI ORCHESTRATOR
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
     SOURCING AGENT   SCREENING AGENT   MATCHING ENGINE
          |                |                |
          v                v                v
    Candidate Search  Resume Analysis  Job Compatibility
          |                |                |
          +----------------+----------------+
                           |
                           v
                   INTERVIEW AGENT
                           |
                           v
                  EVALUATION AGENT
                           |
                           v
                  SCHEDULING AGENT
                           |
                           v
                   RECRUITER REVIEW
                           |
                           v
                  FINAL HUMAN DECISION
```

### 6.1 Orchestrator Agent

The central coordination component.

Responsibilities:

- Receive recruitment tasks.
- Understand task requirements.
- Select appropriate agents.
- Coordinate agent execution.
- Manage workflow states.
- Handle errors.
- Track agent activities.
- Collect results.
- Request human approval when necessary.

### 6.2 Talent Sourcing Agent

Designed to identify relevant candidates from permitted external sources.

Responsibilities:

- Search for potential candidates.
- Research publicly available professional information.
- Identify relevant skills.
- Discover relevant profiles.
- Collect source references.
- Prepare candidate discovery results.

### 6.3 Resume Screening Agent

Designed to analyze candidate resumes.

Responsibilities:

- Process uploaded resumes.
- Extract candidate information.
- Identify technical skills.
- Extract education and experience.
- Identify relevant projects.
- Produce structured candidate information.
- Highlight information requiring verification.

### 6.4 Candidate Matching Agent

Designed to compare candidate profiles with job requirements.

Responsibilities:

- Analyze job requirements.
- Compare candidate skills.
- Evaluate relevant experience.
- Identify demonstrated skills.
- Identify skill gaps or missing evidence.
- Generate explainable matching results.

### 6.5 Interview Agent

Designed to support structured candidate interviews.

Potential responsibilities:

- Generate role-specific interview questions.
- Conduct structured AI-assisted interviews.
- Support voice or text interaction where implemented.
- Organize interview responses.
- Prepare interview summaries.

### 6.6 Evaluation Agent

Designed to organize candidate evaluation.

Responsibilities:

- Generate structured scorecards.
- Summarize assessment evidence.
- Identify strengths.
- Identify areas requiring further evaluation.
- Prepare recruiter-facing evaluation reports.

### 6.7 Scheduling Agent

Designed to simplify interview coordination.

Responsibilities:

- Assist with interview scheduling.
- Manage interview details.
- Coordinate availability when integrations are configured.
- Send scheduling communications where supported.
- Track interview status.

### 6.8 Company Research Agent

Designed to research companies and relevant job context.

Responsibilities:

- Research public company information.
- Collect company information.
- Identify relevant organizational context.
- Provide source-backed research summaries.

### 6.9 Job Intelligence Agent

Designed to analyze job descriptions and market requirements.

Responsibilities:

- Extract job requirements.
- Identify required skills.
- Identify preferred skills.
- Structure job information.
- Support job matching.

### 6.10 Analytics Agent

Designed to analyze recruitment data.

Responsibilities:

- Summarize recruitment activity.
- Identify pipeline bottlenecks.
- Generate operational reports.
- Present recruitment metrics.

**Important:** The architecture describes the intended agent capabilities. Individual agents must be verified as implemented and operational before being represented as active product features.

---

## 7. System Architecture

RecruitX uses a frontend-backend architecture with PostgreSQL as its primary database.

```text
+--------------------------------------------------+
|                  RECRUITX FRONTEND               |
|                                                  |
|  React + TypeScript + Vite                       |
|                                                  |
|  Admin Portal | HR Portal | Recruiter Portal     |
|                 Candidate Portal                 |
+-------------------------+------------------------+
                          |
                          | REST API
                          |
+-------------------------v------------------------+
|                  FASTAPI BACKEND                 |
|                                                  |
|  Authentication & Authorization                 |
|  Candidate Management                            |
|  Job Management                                  |
|  Application Management                         |
|  Resume Management                               |
|  Matching Services                               |
|  AI Agent Services                               |
+-------------------------+------------------------+
                          |
             +------------+-------------+
             |                          |
             v                          v
+-------------------------+  +---------------------+
|      POSTGRESQL         |  |    AI SERVICES      |
|                         |  |                     |
| Users                   |  | OpenAI Integration  |
| Candidates              |  | Agent Workflows     |
| Jobs                    |  | Matching            |
| Applications            |  | Resume Analysis     |
| Resumes                 |  | Research            |
| Assessments             |  |                     |
| Interviews              |  +---------------------+
| Agent Records           |
+-------------------------+
             |
             v
+-------------------------+
|    EXTERNAL SERVICES    |
|                         |
| Olostep Web Research    |
| Storage Integrations    |
| Calendar Integrations   |
| Communication Services  |
+-------------------------+
```

External integrations are optional and depend on configuration and implementation status.

---

## 8. Technology Stack

### Frontend

| Technology   | Purpose                                   |
| ------------ | ----------------------------------------- |
| React        | User interface                            |
| TypeScript   | Type safety where configured              |
| Vite         | Development server and build tooling      |
| React Router | Frontend routing                          |
| Tailwind CSS | Styling where configured                  |
| Lucide Icons | Interface icons                           |
| Recharts     | Analytics visualizations where configured |

### Backend

| Technology | Purpose             |
| ---------- | ------------------- |
| Python     | Backend development |
| FastAPI    | REST API framework  |
| Pydantic   | Data validation     |
| SQLAlchemy | ORM                 |
| Alembic    | Database migrations |
| JWT        | Authentication      |
| PostgreSQL | Relational database |

### AI and Automation

| Technology | Purpose                                    |
| ---------- | ------------------------------------------ |
| OpenAI API | AI-powered analysis and agent capabilities |
| LangGraph  | Planned/optional agent orchestration       |
| Olostep    | External web search and research           |
| PyMuPDF    | PDF processing where implemented           |

### Development Tools

- Git.
- GitHub.
- Visual Studio Code.
- Postman or equivalent API testing tools.
- Browser developer tools.
- Playwright or equivalent browser automation where configured.

**Note:** This list represents the project technology choices and planned architecture. Check the actual dependency files before assuming every listed library is installed or actively used.

---

## 9. Database Design

RecruitX uses PostgreSQL for structured application data.

The planned database architecture includes the following entities.

| Entity               | Purpose                             |
| -------------------- | ----------------------------------- |
| Users                | Authentication and user information |
| Companies            | Organization information            |
| Company Members      | Company-user relationships          |
| Candidate Profiles   | Candidate details                   |
| Candidate Skills     | Candidate skill records             |
| Jobs                 | Job openings                        |
| Job Skills           | Required and preferred skills       |
| Resumes              | Resume metadata                     |
| Applications         | Candidate-job applications          |
| Match Results        | Candidate-job matching results      |
| Assessments          | Candidate assessments               |
| Assessment Questions | Assessment questions                |
| Assessment Answers   | Candidate answers                   |
| Interviews           | Interview information               |
| Interview Feedback   | Interview evaluation                |
| Communications       | Recruitment communications          |
| Notifications        | User notifications                  |
| Agent Runs           | Agent execution records             |
| Agent Approvals      | Human approval records              |
| Audit Logs           | Important activity history          |
| Research Tasks       | Research task records               |
| Research Sources     | External source references          |
| Research Results     | Research outputs                    |

The actual implemented schema may contain fewer tables as development progresses.

Database migrations are managed using Alembic.

---

## 10. User Roles

RecruitX is designed to support role-based access.

### Admin

Responsibilities:

- Manage platform users.
- Manage organizations.
- Configure system settings.
- Monitor platform operations.
- Review audit information.

### HR Manager

Responsibilities:

- Manage recruitment activities.
- Create and manage jobs.
- Monitor recruitment progress.
- Review candidate evaluations.
- Manage team activities.

### Recruiter

Responsibilities:

- Discover candidates.
- Manage candidate profiles.
- Review resumes.
- Create applications.
- Track application stages.
- Schedule interviews.
- Review AI-generated insights.

### Candidate

Responsibilities:

- Manage personal profile.
- Upload resumes.
- Explore job opportunities.
- Track applications.
- View interview schedules.
- Access permitted feedback and notifications.

Role permissions must be enforced by the backend, not only by frontend navigation.

---

## 11. End-to-End Recruitment Workflow

The intended RecruitX workflow is:

### Step 1 — Create a Job

A recruiter creates a job with:

- Job title.
- Job description.
- Required skills.
- Preferred skills.
- Experience.
- Location.
- Employment type.

### Step 2 — Discover Candidates

The Talent Sourcing Agent can assist with candidate discovery using permitted sources.

### Step 3 — Analyze Resumes

The Resume Screening Agent processes uploaded resumes and prepares structured candidate information.

### Step 4 — Match Candidates

The Matching Engine compares candidate profiles with job requirements.

### Step 5 — Review Candidate Skills

Recruiters inspect:

- Demonstrated skills.
- Skill evidence.
- Experience.
- Projects.
- Relevant qualifications.
- Missing or insufficient evidence.

### Step 6 — Create Applications

Recruiters associate candidates with suitable job openings.

### Step 7 — Conduct Assessments

Candidates may participate in role-specific assessments and interviews as those capabilities are implemented.

### Step 8 — Schedule Interviews

The Scheduling Agent can assist with interview coordination when configured.

### Step 9 — Evaluate Candidates

The Evaluation Agent can prepare structured, evidence-based evaluation summaries.

### Step 10 — Human Hiring Decision

Recruiters and authorized HR personnel review the available evidence and make the final hiring decision.

---

## 12. External Web Research — Olostep

RecruitX plans to use Olostep as an external web research and data collection layer.

Potential applications:

- Public candidate discovery.
- Company research.
- Job market research.
- Job requirement enrichment.
- Public professional information collection.

### Integration Principles

- API keys remain backend-only.
- Use documented APIs.
- Respect website terms and access restrictions.
- Collect only permitted information.
- Store source references where appropriate.
- Handle API failures and rate limits.
- Do not bypass login requirements, CAPTCHAs, or access restrictions.

Olostep is intended to support research workflows. It is not the recruitment database or the AI reasoning engine itself.

---

## 13. Security and Responsible AI

RecruitX is designed with security and responsible AI principles.

### Security

- Password hashing.
- JWT authentication.
- Role-based access control.
- Backend authorization.
- Input validation.
- Secure file handling.
- Environment-based secrets.
- Database access controls.
- Audit logging where implemented.
- Protection of candidate information.

### Responsible AI

AI-generated results should support human decision-making.

RecruitX should:

- Provide explainable matching results.
- Display relevant evidence.
- Identify missing information.
- Avoid fabricated candidate qualifications.
- Avoid protected characteristics in candidate scoring.
- Avoid automatic rejection based on AI scores.
- Require human review for consequential hiring decisions.
- Protect private candidate and interview information.

A match score is an indicator of compatibility with specified job criteria, not a definitive measure of a person's ability or potential.

---

## 14. Project Structure

The repository is organized around a frontend and backend architecture.

Illustrative structure:

```text
RecruitX/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── candidates/
│   │   │       ├── jobs/
│   │   │       ├── applications/
│   │   │       └── auth/
│   │   │
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── ai_agents/
│   │   ├── db/
│   │   └── main.py
│   │
│   ├── alembic/
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── layouts/
│   │   ├── services/
│   │   ├── hooks/
│   │   ├── context/
│   │   ├── types/
│   │   └── App.tsx
│   │
│   ├── public/
│   ├── package.json
│   └── .env.example
│
├── README.md
└── RUNNING_GUIDE.md
```

This is a suggested logical structure. Refer to the actual repository for the current file organization.

---

## 15. Installation and Setup

### Prerequisites

Install:

- Python 3.12.
- Node.js and npm.
- PostgreSQL.
- Git.
- Visual Studio Code (recommended).

### Step 1 — Clone the Repository

```bash
git clone https://github.com/iamanpanchal/RecruitX.git
```

Navigate into the project:

```bash
cd RecruitX
```

### Step 2 — Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE recruitx_db;
```

Use your local PostgreSQL username and password.

### Step 3 — Backend Setup

Open a terminal:

```powershell
cd backend
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

### Step 4 — Backend Environment Variables

Create `backend/.env`:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/recruitx_db

JWT_SECRET=YOUR_RANDOM_SECRET

OPENAI_API_KEY=YOUR_OPENAI_API_KEY

OLOSTEP_API_KEY=YOUR_OLOSTEP_API_KEY

REDIS_URL=
```

Replace placeholders with your own configuration.

Only configure integrations that are actually used by the backend.

Never commit `.env` files or expose API keys in frontend code.

### Step 5 — Apply Database Migrations

From the backend directory:

```powershell
alembic upgrade head
```

### Step 6 — Start Backend Server

```powershell
uvicorn app.main:app --reload --port 8000
```

Backend:

[http://127.0.0.1:8000](http://127.0.0.1:8000)

API documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Step 7 — Frontend Setup

Open a second terminal:

```powershell
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
```

### Step 8 — Start Frontend

```powershell
npm run dev
```

Frontend:

[http://localhost:5173](http://localhost:5173)

---

## 16. API Structure

RecruitX uses a REST API architecture.

The following are representative endpoint patterns. Check the backend OpenAPI documentation for the exact implemented routes and request schemas.

### Authentication

```http
POST /api/v1/auth/register
POST /api/v1/auth/login
GET  /api/v1/auth/me
```

### Candidates

```http
GET    /api/v1/candidates
POST   /api/v1/candidates
GET    /api/v1/candidates/{candidate_id}
PUT    /api/v1/candidates/{candidate_id}
DELETE /api/v1/candidates/{candidate_id}
```

### Jobs

```http
GET    /api/v1/jobs
POST   /api/v1/jobs
GET    /api/v1/jobs/{job_id}
PUT    /api/v1/jobs/{job_id}
DELETE /api/v1/jobs/{job_id}
```

### Applications

```http
GET  /api/v1/applications
POST /api/v1/applications
GET  /api/v1/applications/{application_id}
PUT  /api/v1/applications/{application_id}
```

### Resume Management

Resume upload and download routes depend on the implemented backend router.

Refer to:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

for the exact endpoint definitions.

---

## 17. Current Development Status

RecruitX is under active development.

The following status distinguishes previously implemented foundations from features that still require completion and verification.

| Module                           | Development status              |
| -------------------------------- | ------------------------------- |
| FastAPI backend foundation       | Implemented                     |
| PostgreSQL integration           | Implemented                     |
| Alembic migrations               | Implemented                     |
| Authentication backend           | Implemented                     |
| Candidate model and API          | Implemented                     |
| Candidate CRUD/search/pagination | Implemented                     |
| Candidate frontend               | Initial implementation          |
| Resume upload/download endpoints | Implemented                     |
| Jobs CRUD/search/pagination API  | Implemented                     |
| Jobs frontend                    | Initial implementation          |
| Applications foundation          | Implemented                     |
| Duplicate application prevention | Implemented                     |
| Application stage updates        | Implemented                     |
| Candidate skill visualization    | Planned / in development        |
| AI candidate matching            | Planned / in development        |
| Multi-agent orchestration        | Architecture planned            |
| Resume AI parsing                | Planned / verify implementation |
| Talent sourcing agent            | Planned                         |
| Interview agent                  | Planned                         |
| Evaluation agent                 | Planned                         |
| Scheduling agent                 | Planned                         |
| Olostep research workflows       | Integration foundation          |
| Analytics dashboard              | Planned                         |
| Production deployment            | Pending verification            |

The status should be updated as features are completed and tested.

---

## 18. Development Roadmap

### Phase 1 — Core Foundation

- Backend architecture.
- Frontend architecture.
- PostgreSQL.
- Authentication.
- Role-based access.

### Phase 2 — Recruitment Management

- Candidate management.
- Resume management.
- Job management.
- Application management.
- Search and filtering.

### Phase 3 — AI Intelligence

- Resume parsing.
- Candidate skill extraction.
- AI candidate matching.
- Candidate skill visualization.
- Explainable matching results.

### Phase 4 — Multi-Agent Recruitment

- Orchestrator.
- Talent sourcing.
- Resume screening.
- Company research.
- Job intelligence.
- Agent execution tracking.

### Phase 5 — Interview and Assessment

- AI-assisted interviews.
- Assessment generation.
- Candidate evaluation.
- Interview scheduling.
- Structured feedback.

### Phase 6 — Research and Automation

- Olostep integration.
- External research workflows.
- Agent communication.
- Workflow approvals.
- Notifications.

### Phase 7 — Analytics and Production

- Recruitment analytics.
- Reporting.
- Security audit.
- Automated testing.
- Performance improvements.
- Deployment.
- Production monitoring.

---

## 19. Future Scope

RecruitX can be expanded with:

- Voice-based AI interviews.
- Real-time interview assistance.
- Advanced candidate discovery.
- Calendar integration.
- Automated recruitment reporting.
- Intelligent candidate recommendations.
- Recruitment workflow automation.
- Multi-company SaaS architecture.
- Team collaboration.
- Advanced analytics.
- Agent monitoring and observability.
- Human approval workflows.

These capabilities are future development opportunities, not necessarily existing functionality.

---

## 20. Expected Impact

RecruitX aims to deliver value to multiple stakeholders.

### For Recruiters

- Less repetitive administrative work.
- Faster candidate discovery.
- Structured candidate evaluation.
- Centralized recruitment workflows.
- Better visibility into hiring progress.

### For HR Managers

- Improved recruitment coordination.
- Better operational insights.
- Centralized job and candidate management.
- More consistent evaluation workflows.

### For Candidates

- Organized application tracking.
- Centralized candidate profiles.
- Better visibility into recruitment progress.
- More structured interview processes.

### For Organizations

- More efficient recruitment operations.
- Reduced manual workflow overhead.
- Better access to recruitment insights.
- Scalable recruitment infrastructure.

These are intended benefits; actual results depend on implementation quality and real-world evaluation.

---

## 21. Contributing

Contributions and suggestions are welcome.

Suggested contribution workflow:

1. Fork the repository.
2. Create a feature branch.
3. Implement changes.
4. Add or update tests.
5. Run the application.
6. Verify functionality.
7. Submit a pull request.

Maintain existing project conventions and avoid committing secrets or personal candidate data.

---

## 22. License

Choose and add an appropriate open-source license before distributing the project.

Until a license is added, all rights remain with the copyright holder.

---

## 23. Project Information

**Project Name:** RecruitX

**Category:** Autonomous AI Recruitment Platform

**Core Concept:** Multi-Agent AI Recruitment Automation

**Backend:** FastAPI + Python

**Frontend:** React + Vite

**Database:** PostgreSQL

**AI:** OpenAI integration and modular AI agent architecture

**Web Research:** Olostep integration

**Repository:** [https://github.com/iamanpanchal/RecruitX](https://github.com/iamanpanchal/RecruitX)

---

\<p align="center">
&#x20; \<strong>RecruitX — Hire Smarter. Discover Better. Build Stronger Teams.\</strong>
\</p>

\<p align="center">
&#x20; Built to make recruitment more intelligent, transparent, and efficient.
\</p>
