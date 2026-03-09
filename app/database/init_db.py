"""Script to initialize the database and create an admin user."""
from sqlalchemy.orm import Session
from .session import engine, SessionLocal
from ..models import base, user, uploaded_file, game_result
from ..services import auth_service


def init():
    base.Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()
    # create default admin user
    if not db.query(user.User).filter(user.User.username == "admin").first():
        auth_service.create_user(db, username="admin", email="admin@example.com", password="testing123")
    db.close()


if __name__ == "__main__":
    init()
    print("Database initialized")
