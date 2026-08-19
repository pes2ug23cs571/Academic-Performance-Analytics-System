# tests/integration/test_db_interaction.py
from app_admin import User

def test_add_and_approve_user(db_session):
    user = User(student_id="S101", name="Charlie", email="charlie@example.com", role="student", is_approved=False)
    db_session.add(user)
    db_session.commit()

    fetched = db_session.query(User).filter_by(student_id="S101").first()
    assert fetched is not None
    assert fetched.is_approved is False

    # Approve
    fetched.is_approved = True
    db_session.commit()

    updated = db_session.query(User).filter_by(student_id="S101").first()
    assert updated.is_approved is True
