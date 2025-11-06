from typing import List, Optional
from sqlmodel import SQLModel, Field, Relationship, create_engine, Session, select
import os

DATABASE_FILE = os.environ.get("MERGINGTON_DB", "./data/mergington.db")
os.makedirs(os.path.dirname(DATABASE_FILE), exist_ok=True)

sqlite_url = f"sqlite:///{DATABASE_FILE}"
engine = create_engine(sqlite_url, echo=False, connect_args={"check_same_thread": False})


class Participant(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str
    activity_id: int = Field(foreign_key="activity.id")


class Activity(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: Optional[str] = None
    schedule: Optional[str] = None
    max_participants: int = 0
    participants: List[Participant] = Relationship(back_populates="activity")


Participant.activity = Relationship(back_populates="participants")


def create_db():
    SQLModel.metadata.create_all(engine)


def get_session():
    return Session(engine)


def activities_to_dict(session: Session):
    """Return activities formatted like the legacy in-memory structure."""
    result = {}
    activities = session.exec(select(Activity)).all()
    for a in activities:
        parts = session.exec(select(Participant).where(Participant.activity_id == a.id)).all()
        result[a.name] = {
            "description": a.description,
            "schedule": a.schedule,
            "max_participants": a.max_participants,
            "participants": [p.email for p in parts],
        }
    return result
