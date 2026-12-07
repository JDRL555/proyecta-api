from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from ...shared.config import db, responses

from .user_controller import UserController
from .user_models import UserCreate

res = responses.custom_response

controller = UserController()

router = APIRouter(
  prefix="/users",
  responses={
    404: res(None, "Usuario no encontrado.", 404, True),
    401: res(None, "No tienes acceso. Por favor, inicia sesión primero.", 401, True),
    403: res(None, "No tienes permiso suficiente.", 403, True),
  }
)

@router.get("/")
async def get_users(session: Session = Depends(db.get_session)):
  return await controller.get_users(session)

@router.get("/{user_id}")
async def get_user(session: Session = Depends(db.get_session), user_id: int = None):
  return await controller.get_user(session, user_id)

@router.post("/")
async def create_user(user: UserCreate, session: Session = Depends(db.get_session)):
  return await controller.create_user(user=user, session=session)