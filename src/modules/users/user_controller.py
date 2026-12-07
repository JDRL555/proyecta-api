from fastapi import Depends
from fastcrud import FastCRUD
from sqlmodel import Session

from .user_models import User, UserCreate, UserRead
from ...shared.config import db, responses

res = responses.custom_response
crud = FastCRUD(User)

class UserController:
  async def get_users(self, session: Session = Depends(db.get_session), offset: int = 0, limit: int = 50):
    result = await crud.get_multi(db=session, offset=offset, limit=limit)
    result['data'] = [UserRead.model_validate(u).model_dump() for u in result.get("data", [])]
    
    return res(result)
  
  async def get_user(self, session: Session = Depends(db.get_session), user_id: int = None):
    result = await crud.get(db=session, id=user_id)

    if not result:
      return res(None, "Usuario no encontrado.", 404, True)
    
    safe_user = UserRead.model_validate(result['data']).model_dump()
    return res(safe_user)
  
  async def create_user(self, user: UserCreate, session: Session = Depends(db.get_session)):
    created = await crud.create(db=session, object=user)
    safe_user = UserRead.model_validate(created).model_dump()
    
    return res(safe_user, "Usuario creado exitosamente.", 201)