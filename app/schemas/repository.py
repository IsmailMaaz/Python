from pydantic import BaseModel, Field

class RepositoryCreate(BaseModel):
    owner: str = Field(..., min_length=1)
    repo: str = Field(..., min_length=1)

class RepositoryUpdate(BaseModel):
    description: str | None = None

class RepositoryResponse(BaseModel):
    id: str
    name: str
    owner: str
    stars: int
    forks: int
    open_issues: int
    description: str | None

    class Config:
        orm_mode = True
