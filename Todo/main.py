from contextlib import asynccontextmanager

from fastapi import FastAPI

from Todo.api.routes.todo_routes import router as todo_router
from Todo.core.config import settings
from Todo.db.database import Base, engine
from Todo.db.models import todo as _todo_model  # noqa: F401 - register models on Base.metadata


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    yield

    engine.dispose()


app = FastAPI(
    title=settings.app_name,
    description=settings.app_desc,
    version=settings.app_version,
    lifespan=lifespan
)

app.include_router(todo_router)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
