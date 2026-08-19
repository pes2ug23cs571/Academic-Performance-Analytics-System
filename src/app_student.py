# app_student.py
import os
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# --------------------------
# CONFIG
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
    name = Column(String(120))
    student_id = Column(String(64))
    email = Column(String(120))
    role = Column(String(50))

class StudentProfile(Base):
    __tablename__ = "student_profiles"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    department = Column(String(100))
    year = Column(Integer)
    phone = Column(String(15))
    address = Column(String(255))
    user = relationship("User")

Base.metadata.create_all(bind=engine)

# --------------------------
# FUNCTIONS
# --------------------------
def get_db():
    return SessionLocal()

def get_user_by_email(email):
    db = get_db()
    u = db.query(User).filter(User.email == email).first()
    db.close()
    return u

def ensure_student_profile(uid):
    db = get_db()
    p = db.query(StudentProfile).filter(StudentProfile.user_id == uid).first()
    if not p:
        p = StudentProfile(user_id=uid)
        db.add(p)
        db.commit()
        db.refresh(p)
    db.close()
    return p

# --------------------------
# UI
# --------------------------
def main():
    st.title("🎓 Student Profile Management")
    email = st.text_input("Enter your registered Email")
    if email:
        user = get_user_by_email(email)
        if not user:
            st.error("No such user found.")
            return
        st.success(f"Welcome {user.name} ({user.student_id})")
        profile = ensure_student_profile(user.id)
        db = get_db()
        profile = db.query(StudentProfile).filter(StudentProfile.user_id == user.id).first()
        st.subheader("📋 Update Profile")
        dept = st.text_input("Department", value=profile.department or "")
        year = st.number_input("Year", min_value=1, max_value=8, value=profile.year or 1)
        phone = st.text_input("Phone", value=profile.phone or "")
        address = st.text_area("Address", value=profile.address or "")
        if st.button("💾 Save"):
            profile.department = dept
            profile.year = int(year)
            profile.phone = phone
            profile.address = address
            db.commit()
            st.success("Profile updated successfully!")
        db.close()

if __name__ == "__main__":
    main()