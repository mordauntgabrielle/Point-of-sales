from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.user_repository import UserRepository

class UserService:
    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def get_user(self, user_id: int):
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User record not found"
            )
        return user

    def get_all_users(self):
        return self.repository.get_all()

    def create_user(self, data: dict):
        existing_user = self.repository.get_by_username(data["username"])
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username is already registered"
            )
        return self.repository.create(data)

    def update_user(self, user_id: int, data: dict):
        self.get_user(user_id)
        return self.repository.update(user_id, data)

    def delete_user(self, user_id: int):
        self.get_user(user_id)
        return self.repository.delete(user_id)