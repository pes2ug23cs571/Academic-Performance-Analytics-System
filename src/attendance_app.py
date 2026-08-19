import streamlit as st
import mysql.connector
import pandas as pd
from datetime import date

# ============================
# 1️⃣ MySQL Connection Function
# ============================
def get_conn():
    return mysql.connector.connect(
        host="localhost",        # Change if needed
        user="root",             # Your MySQL username
        password="shrusti@2004",  # ← Change this to your real MySQL password
        database="epic1"    # ✅ Database created in Workbench
    )

# ============================
# 2️⃣ Helper Functions
# ============================
def get_courses():
    conn = get_conn()
    df = pd.read_sql("SELECT id, course_name FROM courses", conn)
    conn.close()
    return df

def get_students(course_id):
    conn = get_conn()
    query = f"""
        SELECT u.id, u.name 
        FROM users u
        JOIN student_courses sc ON sc.student_id = u.id
        WHERE sc.course_id = {int(course_id)}
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def save_attendance(course_id, teacher_id, records):
    conn = get_conn()
    cursor = conn.cursor()
    for student_id, status in records.items():
        cursor.execute("""
            INSERT INTO attendance_records (student_id, course_id, teacher_id, attendance_date, status)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            int(student_id),
            int(course_id),
            int(teacher_id),
            date.today(),
            status
        ))
    conn.commit()
    conn.close()

def fetch_attendance(course_id):
    conn = get_conn()
    query = f"""
        SELECT a.attendance_date, u.name AS student_name, a.status
        FROM attendance_records a
        JOIN users u ON a.student_id = u.id
        WHERE a.course_id = {int(course_id)}
        ORDER BY a.attendance_date DESC;
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# ============================
# 3️⃣ Streamlit App UI
# ============================
st.set_page_config(page_title="Attendance Tracker", layout="centered")
st.title("📋 Student Attendance Management")

# Sidebar - teacher login simulation
st.sidebar.header("Teacher Info")
teacher_email = st.sidebar.text_input("Enter your teacher email", "john.smith@school.com")

# Get teacher ID
conn = get_conn()
cursor = conn.cursor(dictionary=True)
cursor.execute("SELECT id, name FROM users WHERE email = %s AND role = 'teacher'", (teacher_email,))
teacher = cursor.fetchone()
conn.close()

if not teacher:
    st.warning("⚠️ No teacher found with this email.")
    st.stop()

st.sidebar.success(f"Welcome, {teacher['name']} 👋")

# Select course
courses = get_courses()
if courses.empty:
    st.error("No courses found. Please add courses in the database.")
    st.stop()

course_names = courses["course_name"].tolist()
course_choice = st.selectbox("Select Course", course_names)

if course_choice:
    course_id = courses.loc[courses["course_name"] == course_choice, "id"].values[0]
    students = get_students(course_id)

    st.subheader(f"Mark Attendance for {course_choice}")
    attendance_records = {}

    for _, row in students.iterrows():
        sid = int(row["id"])  # ✅ ensure Python int
        status = st.radio(
            f"{row['name']}",
            ["Present", "Absent", "Late"],
            key=sid,
            horizontal=True
        )
        attendance_records[sid] = status

    if st.button("✅ Save Attendance"):
        save_attendance(course_id, teacher["id"], attendance_records)
        st.success("Attendance saved successfully!")

    st.divider()
    st.subheader("📊 Attendance History")
    df = fetch_attendance(course_id)
    if not df.empty:
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No attendance data yet.")
