from fastapi import FastAPI
from .api.routes import router
from app.db.session import engine
from app.db.base import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="GitHub Repository Metadata Service")

app.include_router(router)
