from typing import Generic, Sequence, Type, TypeVar
from sqlmodel import Session, SQLModel, select

ModelT = TypeVar("ModelT", bound=SQLModel)
CreateT = TypeVar("CreateT", bound=SQLModel)
UpdateT = TypeVar("UpdateT", bound=SQLModel)

class BaseRepository(Generic[ModelT, CreateT, UpdateT]):
	def __init__(self, session: Session, model: Type[ModelT]):
		self.session = session
		self.model = model

	def create(self, data: CreateT)->ModelT:
		obj = self.model.model_validate(data)
		self.session.add(obj)
		self.session.commit()
		self.session.refresh(obj)
		return obj

	def get_all(self, skip: int = 0, limit: int = 100)-> Sequence[ModelT]:
		statement = select(self.model).offset(skip).limit(limit)
		return self.session.exec(statement).all()

	def get_one(self, obj_id: int)-> ModelT | None:
		return self.session.get(self.model, obj_id)

	def update(self, obj: ModelT, data: UpdateT)-> ModelT:
		obj.sqlmodel_update(data.model_dump(exclude_unset=True))
		self.session.add(obj)
		self.session.commit()
		self.session.refresh(obj)
		return obj

	def delete(self, obj: ModelT)-> None:
		self.session.delete(obj)
		self.session.commit()
