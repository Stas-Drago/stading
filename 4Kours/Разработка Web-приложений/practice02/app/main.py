from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Base, Task
from app.routers import fitness, tasks


def seed_tasks() -> None:
    with Session(engine) as session:
        existing_task = session.scalar(select(Task.id).limit(1))
        if existing_task is None:
            session.add_all(
                [
                    Task(title="Study HTTP", completed=True),
                    Task(title="Create a FastAPI project", completed=True),
                    Task(title="Connect PostgreSQL", completed=False),
                    Task(title="Write an SQL query", completed=False),
                    Task(title="Learn SQLAlchemy", completed=False),
                ]
            )
            session.commit()


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(engine)
    seed_tasks()
    yield


app = FastAPI(
    title="Fitness Club Tasks API",
    description="Practices 02, 04, and 05: FastAPI, PostgreSQL, and SQLAlchemy ORM.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/info")
def info():
    return {
        "project": "Fitness Club Tasks API",
        "version": "1.0",
        "storage": "PostgreSQL with SQLAlchemy ORM",
        "entities": ["Client", "Trainer", "Task"],
    }


app.include_router(fitness.router)
app.include_router(tasks.router)
