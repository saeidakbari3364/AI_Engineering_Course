from sqlalchemy.orm import Session
from app.models.user import User
from sqlalchemy import select


def get_by_username(db: Session, username: str) -> User | None:
    return db.scalar(select(User).where(User.username == username))


def get_by_id(db: Session, user_id: int) -> User | None:
    # return db.scalar(select(User).where(User.id == id))
    return db.get(User, user_id)


def create_user(db: Session, *, username: str, hashed_password: str) -> User:
    existing = get_by_username(db, username=username)
    if existing:
        raise Exception("User already exists")
    user = User(username=username, hashed_password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
