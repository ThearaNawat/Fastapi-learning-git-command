from fastapi import APIRouter, Query, status

from api.deps import UserServiceDep
from schemas.user import UserCreate, UserRead, UserUpdate

router = APIRouter(prefix="/user", tags=["users"])


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(data: UserCreate, service: UserServiceDep):
    return service.create(data)


@router.get("", response_model=list[UserRead])
def get_users(
    service: UserServiceDep,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
):
    return service.get_all(skip, limit)


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, service: UserServiceDep):
    return service.get_by_id(user_id)


@router.patch("/{user_id}", response_model=UserRead)
def update_user(user_id: int, data: UserUpdate, service: UserServiceDep):
    return service.update(user_id, data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, service: UserServiceDep):
    service.delete(user_id)