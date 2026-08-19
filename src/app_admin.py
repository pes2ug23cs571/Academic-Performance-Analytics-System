# app_admin.py
import os
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, Integer, String, Boolean, Enum
from sqlalchemy.orm import declarative_base, sessionmaker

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
    student_id = Column(String(64))
    name = Column(String(120))
    email = Column(String(120))
    role = Column(Enum("admin", "student", "teacher", "parent"))
    is_approved = Column(Boolean, default=False)

Base.metadata.create_all(bind=engine)

# --------------------------
# ADMIN DASHBOARD
# --------------------------
def get_db():
    return SessionLocal()

def admin_dashboard():
    st.header("🧑‍💼 Admin Dashboard — Approve Users")
    db = get_db()
    pending = db.query(User).filter(User.is_approved == False, User.role != "admin").all()
    if not pending:
        st.info("✅ No pending approvals")
    else:
        for u in pending:
            cols = st.columns([3, 1, 1])
            cols[0].write(f"{u.student_id} | {u.name} | {u.email} | {u.role}")
            if cols[1].button(f"Approve {u.id}", key=f"a{u.id}"):
                u.is_approved = True
                db.commit()
                st.success(f"Approved {u.email}")
                st.rerun()
            if cols[2].button(f"Reject {u.id}", key=f"r{u.id}"):
                db.delete(u)
                db.commit()
                st.warning(f"Rejected {u.email}")
                st.rerun()
    db.close()

def main():
    st.title("EPIC-001 — Admin Approval System")
    admin_dashboard()

if __name__ == "__main__":
    main()