from src.auth import create_user, verify_login, get_user_by_email, User, get_db
from werkzeug.security import generate_password_hash, check_password_hash


def test_password_hashing():
    password = "secret123"
    hashed = generate_password_hash(password)
    assert check_password_hash(hashed, password)


def test_create_user_and_retrieve():
    db = get_db()
    user = User(
        student_id="S100",
        name="Test User",
        email="test@user.com",
        password_hash=generate_password_hash("pass123"),
        role="student",
        is_approved=True
    )
    db.add(user)
    db.commit()

    found = db.query(User).filter(User.email == "test@user.com").first()
    assert found is not None
    assert found.name == "Test User"
    db.close()


def test_verify_login_correct():
    user, err = verify_login("test@user.com", "pass123")
    assert err is None
    assert user.email == "test@user.com"


def test_verify_login_incorrect_password():
    _, err = verify_login("test@user.com", "wrongpass")
    assert err == "Incorrect password"


def test_user_not_found():
    _, err = verify_login("noone@xyz.com", "abc")
    assert err == "User not found"
