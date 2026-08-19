# tests/integration/test_student_integration.py
import pytest
from app_student import Base, User, StudentProfile

def test_add_user_and_profile(db_session):
    user = User(name="Alice", email="alice@example.com")
    db_session.add(user)
    db_session.commit()

    profile = StudentProfile(user_id=user.id, department="CSE")
    db_session.add(profile)
    db_session.commit()

    fetched = db_session.query(StudentProfile).filter_by(user_id=user.id).first()
    assert fetched.department == "CSE"
