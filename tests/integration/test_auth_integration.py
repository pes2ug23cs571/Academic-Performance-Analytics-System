from src.auth import create_user, verify_login, get_user_by_email


def test_register_and_login_flow():
    create_user("S102", "Integration User", "int@user.com", "pass123", "student", approved=True)

    user = get_user_by_email("int@user.com")
    assert user is not None
    assert user.role == "student"

    logged_in_user, err = verify_login("int@user.com", "pass123")
    assert err is None
    assert logged_in_user.email == "int@user.com"

    _, err = verify_login("int@user.com", "wrong")
    assert err == "Incorrect password"


def test_unapproved_user_cannot_login():
    create_user("S103", "Pending User", "pending@user.com", "abc123", "student", approved=False)
    _, err = verify_login("pending@user.com", "abc123")
    assert err == "Awaiting admin approval"
