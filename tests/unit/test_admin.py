# tests/unit/test_user_model.py
from app_admin import User

def test_create_user():
    u = User(student_id="S001", name="Alice", email="alice@example.com", role="student", is_approved=False)
    assert u.is_approved is False  # explicitly set False

def test_user_approval_flag():
    u = User(student_id="S002", name="Bob", email="bob@example.com", role="student", is_approved=True)
    assert u.is_approved is True
