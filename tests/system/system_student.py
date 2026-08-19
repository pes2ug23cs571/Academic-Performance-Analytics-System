# tests/system/test_student_dashboard.py
import pytest
from app_student import User, StudentProfile, ensure_student_profile, get_user_by_email
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app_student import Base

@pytest.fixture(scope="function")
def db_session():
    engine = create_engine("sqlite:///:memory:", echo=False)
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()
    Base.metadata.drop_all(engine)

def test_ensure_student_profile_creates_profile(db_session):
    # Add user
    user = User(student_id="S303", name="Charlie", email="charlie@example.com", role="student")
    db_session.add(user)
    db_session.commit()

    # Ensure profile creation
    profile = ensure_student_profile(user.id)
    assert profile is not None
    assert profile.user_id == user.id

def test_get_user_by_email_returns_correct_user(db_session, monkeypatch):
    # Add user to session
    user = User(student_id="S304", name="Dana", email="dana@example.com", role="student")
    db_session.add(user)
    db_session.commit()

    # Patch get_db to return our session
    monkeypatch.setattr("app_student.get_db", lambda: db_session)

    fetched_user = get_user_by_email("dana@example.com")
    assert fetched_user is not None
    assert fetched_user.name == "Dana"
