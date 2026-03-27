from sqlalchemy.orm import Session
from app.models.user import User

class UserRepository:

    def create(self, db: Session, data):
        user = User(**data)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def get_all(self, db: Session):
        return db.query(User).all()
    
    def get_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()