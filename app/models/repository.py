import uuid
from sqlalchemy import Column, String, Integer, Text
from app.db.base import Base

class Repository(Base):
    __tablename__ = "repositories"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, index=True, nullable=False)
    owner = Column(String, nullable=False)
    stars = Column(Integer, nullable=False)
    forks = Column(Integer, nullable=False)
    open_issues = Column(Integer, nullable=False)
    description = Column(Text)
