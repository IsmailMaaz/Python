from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.repository import Repository
from app.schemas.repository import (
    RepositoryCreate,
    RepositoryUpdate,
    RepositoryResponse
)
from app.services.github import fetch_repo

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST
@router.post("/repositories", response_model=RepositoryResponse, status_code=201)
async def create_repo(payload: RepositoryCreate, db: Session = Depends(get_db)):
    data = await fetch_repo(payload.owner, payload.repo)
    repo = Repository(**data)
    db.add(repo)
    db.commit()
    db.refresh(repo)
    return repo

# GET
@router.get("/repositories/{repo_id}", response_model=RepositoryResponse)
def get_repo(repo_id: str, db: Session = Depends(get_db)):
    repo = db.query(Repository).filter_by(id=repo_id).first()
    if not repo:
        raise HTTPException(404, "Repository not found")
    return repo

# PUT
@router.put("/repositories/{repo_id}", response_model=RepositoryResponse)
def update_repo(repo_id: str, payload: RepositoryUpdate, db: Session = Depends(get_db)):
    repo = db.query(Repository).filter_by(id=repo_id).first()
    if not repo:
        raise HTTPException(404, "Repository not found")

    if payload.description is not None:
        repo.description = payload.description

    db.commit()
    db.refresh(repo)
    return repo

# DELETE
@router.delete("/repositories/{repo_id}", status_code=204)
def delete_repo(repo_id: str, db: Session = Depends(get_db)):
    repo = db.query(Repository).filter_by(id=repo_id).first()
    if not repo:
        raise HTTPException(404, "Repository not found")

    db.delete(repo)
    db.commit()
