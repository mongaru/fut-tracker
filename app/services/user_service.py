from sqlalchemy.orm import Session
from ..models import user as user_model


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(user_model.User).offset(skip).limit(limit).all()


def get_user(db: Session, user_id: int):
    return db.query(user_model.User).filter(user_model.User.id == user_id).first()


def create_user(db: Session, user: user_model.User):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int):
    u = db.query(user_model.User).get(user_id)
    if u:
        db.delete(u)
        db.commit()
        return True
    return False
