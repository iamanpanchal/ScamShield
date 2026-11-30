from uuid import UUID
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.responses import FileResponse
from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session
import shutil, os
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.candidate import Candidate, CandidateStatus
from app.models.user import User

router = APIRouter(prefix="/candidates", tags=["Candidates"])

UPLOAD_DIR = Path("uploads/resumes")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
MAX_SIZE = 5 * 1024 * 1024

@router.get("/")
def list_candidates(q: str | None = None, status: str | None = None, page: int = 1, size: int = 20, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    stmt = select(Candidate)
    if q:
        stmt = stmt.where(or_(Candidate.full_name.ilike(f"%{q}%"), Candidate.email.ilike(f"%{q}%")))
    if status:
        stmt = stmt.where(Candidate.status == status)
    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    items = db.scalars(stmt.offset((page-1)*size).limit(size)).all()
    return {"items": [c.__dict__ for c in items], "total": total, "page": page, "size": size}

@router.post("/", status_code=201)
def create_candidate(payload: dict, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = Candidate(full_name=payload.get("full_name",""), email=payload.get("email","").lower().strip(), phone=payload.get("phone"), location=payload.get("location"), summary=payload.get("summary"), skills=payload.get("skills",[]), linkedin=payload.get("linkedin"), portfolio=payload.get("portfolio"), created_by=user.id)
    db.add(c); db.commit(); db.refresh(c)
    return c.__dict__

@router.get("/{cid}")
def get_candidate(cid: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = db.get(Candidate, cid)
    if not c: raise HTTPException(404, "Not found")
    return c.__dict__

@router.patch("/{cid}")
def update_candidate(cid: UUID, payload: dict, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = db.get(Candidate, cid)
    if not c: raise HTTPException(404, "Not found")
    for k,v in payload.items():
        if hasattr(c,k): setattr(c,k,v)
    db.commit(); db.refresh(c)
    return c.__dict__

@router.post("/{cid}/resume", status_code=200)
async def upload_resume(cid: UUID, file: UploadFile = File(...), db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = db.get(Candidate, cid)
    if not c: raise HTTPException(404, "Not found")
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Only PDF files are allowed")
    content = await file.read()
    if len(content) > MAX_SIZE:
        raise HTTPException(413, "File too large (max 5MB)")
    safe = f"{cid}.pdf"
    dest = UPLOAD_DIR / safe
    dest.write_bytes(content)
    c.resume_path = str(dest)
    db.commit(); db.refresh(c)
    return {"resume_path": c.resume_path}

@router.get("/{cid}/resume")
def download_resume(cid: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = db.get(Candidate, cid)
    if not c or not c.resume_path: raise HTTPException(404, "No resume")
    p = Path(c.resume_path)
    if not p.exists(): raise HTTPException(404, "File missing")
    return FileResponse(str(p), media_type="application/pdf", filename=f"{c.full_name}.pdf")
