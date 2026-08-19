# tests/unit/test_student_model.py
import pytest
from app_student import User, StudentProfile  # keep your app_student.py untouched

def test_create_user(db_session):
    # db_session is automatically provided by pytest via conftest.py
    user = User(name="Alice", email="alice@example.com")
    db_session.add(user)
    db_session.commit()

    fetched = db_session.query(User).filter_by(email="alice@example.com").first()
    assert fetched.name == "Alice"

def test_create_student_profile(db_session):
    # create a user first
    user = User(name="Bob", email="bob@example.com")
    db_session.add(user)
    db_session.commit()

    # then create the student's profile
    profile = StudentProfile(user_id=user.id, department="CSE")
    db_session.add(profile)
    db_session.commit()

    # fetch and assert
    fetched = db_session.query(StudentProfile).filter_by(user_id=user.id).first()
    assert fetched.department == "CSE"
