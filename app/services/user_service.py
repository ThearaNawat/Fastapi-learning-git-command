from sqlmodel import Session
from repository.user_repository import UserRepository
from schemas.user import UserCreate, UserUpdate
from model.user import User
from core.exception import ConflictError, NotFoundError
from typing import Sequence
class UserService:
    
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create_user(self, user_data: UserCreate) -> User:
        if self.repo.get_by_email(user_data.email):
            raise ConflictError(f"User with email {user_data.email} already exists")
        return self.repo.create(user_data)

    def update_user(self, user_id: int, user_data: UserUpdate) -> User:
        user = self.get_user_by_id(user_id)
        if not user:
            raise NotFoundError(f"User with id {user_id} not found")

        return self.repo.update(user, user_data)
    
    def get_all_users(self, skip: int = 0, limit: int = 100) -> Sequence[User]:
        return self.repo.get_all(skip=skip, limit=limit)

    def get_user_by_id(self, user_id: int) -> User | None:
        return self.repo.get_one(user_id)

    def delete_user(self, user_id: int) -> None:
        self.repo.delete(self.get_user_by_id(user_id))
    
