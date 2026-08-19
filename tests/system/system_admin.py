# tests/system/test_admin_dashboard.py
from app_admin import User

def test_pending_users_display(db_session):
    # Add a pending user
    user = User(student_id="S201", name="Frank", email="frank@example.com", role="student", is_approved=False)
    db_session.add(user)
    db_session.commit()

    # Fetch and approve manually
    fetched = db_session.query(User).filter_by(student_id="S201").first()
    assert fetched is not None
    assert fetched.is_approved is False

    # Simulate admin approving
    fetched.is_approved = True
    db_session.commit()

    approved = db_session.query(User).filter_by(student_id="S201").first()
    assert approved.is_approved is True
