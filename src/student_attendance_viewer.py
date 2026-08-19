import streamlit as st
import mysql.connector
import pandas as pd

# ============================
# 1️⃣ MySQL Connection Function
# ============================
def get_conn():
    return mysql.connector.connect(
        host="localhost",        # Change if needed
        user="root",             # Your MySQL username
        password="shrusti@2004",  # ← Change to your real password
        database="epic1"    # ✅ Your DB name
    )

# ============================
# 2️⃣ Helper Functions
# ============================
def get_student_by_email(email):
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name FROM users WHERE email = %s AND role = 'student'", (email,))
    student = cursor.fetchone()
    conn.close()
    return student

def get_courses_for_student(student_id):
    conn = get_conn()
    query = f"""
        SELECT c.id, c.course_name 
        FROM courses c
        JOIN student_courses sc ON sc.course_id = c.id
        WHERE sc.student_id = {int(student_id)};
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def fetch_attendance(student_id, course_id):
    conn = get_conn()
    query = f"""
        SELECT attendance_date, status
        FROM attendance_records
        WHERE student_id = {int(student_id)} AND course_id = {int(course_id)}
        ORDER BY attendance_date DESC;
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def calculate_percentage(student_id, course_id):
    conn = get_conn()
    query = f"""
        SELECT 
            SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END) AS presents,
            COUNT(*) AS total_classes
        FROM attendance_records
        WHERE student_id = {int(student_id)} AND course_id = {int(course_id)};
    """
    df = pd.read_sql(query, conn)
    conn.close()

    if df.empty or df['total_classes'][0] == 0:
        return 0.0
    else:
        return round(df['presents'][0] / df['total_classes'][0] * 100, 2)

# ============================
# 3️⃣ Streamlit App UI
# ============================
st.set_page_config(page_title="🎓 Student Attendance Viewer", layout="centered")
st.title("🎓 Student Attendance Dashboard")

st.sidebar.header("Student Login")
student_email = st.sidebar.text_input("Enter your student email", "alice.johnson@student.com")

student = get_student_by_email(student_email)

if not student:
    st.warning("⚠️ No student found with this email.")
    st.stop()

st.sidebar.success(f"Welcome, {student['name']} 👋")

# Load student’s courses
courses = get_courses_for_student(student["id"])
if courses.empty:
    st.error("No courses assigned to this student.")
    st.stop()

course_names = courses["course_name"].tolist()
course_choice = st.selectbox("Select Course", course_names)

if course_choice:
    course_id = courses.loc[courses["course_name"] == course_choice, "id"].values[0]

    st.subheader(f"📘 {course_choice}")
    df = fetch_attendance(student["id"], course_id)

    if not df.empty:
        st.dataframe(df, use_container_width=True)
        percentage = calculate_percentage(student["id"], course_id)
        st.metric(label="✅ Attendance Percentage", value=f"{percentage}%")
    else:
        st.info("No attendance records found yet.")
