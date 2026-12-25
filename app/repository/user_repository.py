from sqlmodel import Session, select
from app.models.user import User
from schemas.user import UserCreate, UserUpdate
from typing import Sequence
from app.repository.base import BaseRepository
class UserRepository(BaseRepository[User, UserCreate, UserUpdate]):

	def __init__(self, session: Session):
		super().__init__(session, User)

	def get_by_email(self, email: str) -> User | None:
		statement = select(User).where(User.email == email)
		return self.session.exec(statement).first()
