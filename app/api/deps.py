from typing import Annotated
from fastapi import Depends
from functools import lru_cache
from sqlmodel import Session
# from core.database import get_session
from repository.user_repository import UserRepository
from services.user_service import UserService

# SessionDep = Annotated[Session, Depends(get_session)]

@lru_cache
def get_user_repository() -> UserRepository:
    # One shared instance, otherwise every request would get an empty store
    return UserRepository()

def get_user_service(
    repo: Annotated[UserRepository, Depends(get_user_repository)],
) -> UserService:
    return UserService(repo)

# def get_user_service(session: SessionDep) -> UserService:
# 	return UserService(UserRepository(session))

UserServiceDep = Annotated[UserService, Depends(get_user_service)]
