from app.repositories.user_repo import UserRepository
from app.exceptions.custom_exceptions import AppException
from app.core.security import hash_password, verify_password


class UserService:

    # ✅ Create User
    def create_user(self, db, user):
        repo = UserRepository()

        # check if email already exists
        existing_user = repo.get_by_email(db, user.email)
        if existing_user:
            raise AppException("Email already registered")

        user_dict = user.dict()

        # 🔐 hash password
        user_dict["hashed_password"] = hash_password(user_dict.pop("password"))

        return repo.create(db, user_dict)

    # ✅ Get all users
    def get_users(self, db):
        return UserRepository().get_all(db)

    # ✅ Get user by ID
    def get_user(self, db, user_id: int):
        user = UserRepository().get_by_id(db, user_id)

        if not user:
            raise AppException("User not found")

        return user

    # ✅ Update user
    def update_user(self, db, user_id: int, data):
        repo = UserRepository()
        user = repo.get_by_id(db, user_id)

        if not user:
            raise AppException("User not found")

        update_data = data.dict(exclude_unset=True)

        # hash password if updating
        if "password" in update_data:
            update_data["hashed_password"] = hash_password(update_data.pop("password"))

        for key, value in update_data.items():
            setattr(user, key, value)

        db.commit()
        db.refresh(user)

        return user

    # ✅ Delete user
    def delete_user(self, db, user_id: int):
        repo = UserRepository()
        user = repo.get_by_id(db, user_id)

        if not user:
            raise AppException("User not found")

        db.delete(user)
        db.commit()

        return {"message": "User deleted successfully"}

    # 🔐 Login (optional but useful)
    def login(self, db, email: str, password: str):
        repo = UserRepository()
        user = repo.get_by_email(db, email)

        if not user:
            raise AppException("Invalid email or password")

        if not verify_password(password, user.hashed_password):
            raise AppException("Invalid email or password")

        return user