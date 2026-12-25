from sqlmodel import SQLModel

class UserCreate(SQLModel):
	name: str
	email: str
	password: str
	is_active: bool

class UserUpdate(UserCreate):
	pass

class UserRead(SQLModel):
	id: int
	name: str
	email: str
	is_active: bool
