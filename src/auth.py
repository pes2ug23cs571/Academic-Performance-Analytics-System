# app_auth.py
import os
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, Integer, String, Boolean, Enum, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# --------------------------
# CONFIG / DB CONNECTION
# --------------------------
load_dotenv()
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "epic1")
DB_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"

engine = create_engine(DB_URL, echo=False, pool_pre_ping=True)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

# --------------------------
# MODELS
# --------------------------
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    student_id = Column(String(64), unique=True, nullable=False)
    name = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum("admin", "student", "teacher", "parent"), default="student", nullable=False)
    is_approved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

# --------------------------
# HELPERS
# --------------------------
def get_db():
    return SessionLocal()

def get_user_by_email(email):
    db = get_db()
    user = db.query(User).filter(User.email == email.lower()).first()
    db.close()
    return user

def create_user(student_id, name, email, password, role="student", approved=False):
    db = get_db()
    hashed = generate_password_hash(password)
    user = User(student_id=student_id, name=name, email=email.lower(), password_hash=hashed, role=role, is_approved=approved)
    db.add(user)
    db.commit()
    db.close()

def verify_login(email, password):
    db = get_db()
    user = db.query(User).filter(User.email == email.lower()).first()
    db.close()
    if not user:
        return None, "User not found"
    if not check_password_hash(user.password_hash, password):
        return None, "Incorrect password"
    if user.role != "admin" and not user.is_approved:
        return None, "Awaiting admin approval"
    return user, None

# --------------------------
# STREAMLIT PAGES
# --------------------------
def register_page():
    st.header("📝 Register New Account")
    with st.form("register_form"):
        role = st.selectbox("Select Role", ["admin", "student", "teacher", "parent"])
        sid = st.text_input("Account ID (S001/T001/ADMIN-001)")
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Register")

    if submitted:
        if get_user_by_email(email):
            st.error("Email already exists")
            return
        auto_approve = True if role == "admin" else False
        create_user(sid, name, email, password, role, auto_approve)
        if auto_approve:
            st.success("Admin created successfully! You can log in.")
        else:
            st.success("Registered! Awaiting admin approval.")

def login_page():
    st.header("🔐 Login")
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

    if submitted:
        user, err = verify_login(email, password)
        if err:
            st.error(err)
        else:
            st.success(f"Welcome, {user.name} ({user.role})")

# --------------------------
# MAIN
# --------------------------
def main():
    st.title("EPIC-001 — Registration & Login")
    page = st.sidebar.radio("Menu", ["Login", "Register"])
    if page == "Login":
        login_page()
    else:
        register_page()

if __name__ == "__main__":
    main()