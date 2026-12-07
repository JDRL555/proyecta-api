from contextlib import asynccontextmanager
from fastapi import FastAPI

from src.shared.config import db

from src.modules.users import user_models
from src.modules.projects import project_models
from src.modules.tasks import task_models

from src.shared.routes.index import app_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.init_db()
    yield


app = FastAPI(title="Proyecta API", lifespan=lifespan)

app.include_router(app_router)