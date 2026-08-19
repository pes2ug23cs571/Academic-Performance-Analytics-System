import streamlit as st
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------------
# MySQL Connection
# ----------------------------------
def get_conn():
    return mysql.connector.connect(
        host="localhost",
        user="root",                 # change this if needed
        password="342raksha",     # your MySQL password
        database="epic1" # make sure this DB exists
    )

# ----------------------------------
# Streamlit UI
# ----------------------------------
st.set_page_config(page_title="👨‍👩‍👧 Parent Dashboard", layout="centered")
st.title("👨‍👩‍👧 Parent Dashboard – Track Your Child’s Progress")
st.markdown("Enter your child’s **Student ID** to view marks and attendance summary.")

# ----------------------------------
# Input Section (ID validation)
# ----------------------------------
student_id_input = st.text_input("Enter Student ID:")

if student_id_input:
    if not student_id_input.isdigit():
        st.error("❌ Please enter digits only (no +, -, or letters).")
        st.stop()

    student_id = int(student_id_input)

    # ----------------------------------
    # Database Queries
    # ----------------------------------
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)

    # Check student exists
    cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))
    student = cursor.fetchone()

    if not student:
        st.error("🚫 No student found with that ID.")
    else:
        st.success(f"✅ Viewing progress for **{student['name']}** (Class: {student['class']})")

        # Fetch marks
        cursor.execute("""
            SELECT subject_name, marks
            FROM marks
            WHERE student_id = %s
        """, (student_id,))
        marks_data = cursor.fetchall()

        # Fetch attendance
        cursor.execute("""
            SELECT COUNT(*) AS total_days,
                   SUM(CASE WHEN status='Present' THEN 1 ELSE 0 END) AS present_days
            FROM attendance
            WHERE student_id = %s
        """, (student_id,))
        attendance_data = cursor.fetchone()

        conn.close()

        # ----------------------------------
        # Marks Summary
        # ----------------------------------
        if marks_data:
            df_marks = pd.DataFrame(marks_data)
            df_marks["marks"] = df_marks["marks"].astype(float)
            avg_marks = df_marks["marks"].mean()

            st.subheader("📘 Marks Summary")
            st.dataframe(df_marks, use_container_width=True)
            st.metric("Average Marks", f"{avg_marks:.2f}")

            # Marks Chart
            fig1, ax1 = plt.subplots()
            ax1.bar(df_marks["subject_name"], df_marks["marks"], color="skyblue")
            ax1.set_xlabel("Subject")
            ax1.set_ylabel("Marks")
            ax1.set_title("Marks by Subject")
            ax1.set_ylim(0, 100)
            st.pyplot(fig1)
        else:
            st.info("No marks recorded for this student yet.")

        # ----------------------------------
        # Attendance Summary
        # ----------------------------------
        if attendance_data and attendance_data["total_days"]:
            total_days = attendance_data["total_days"]
            present_days = attendance_data["present_days"] or 0
            attendance_percent = (present_days / total_days) * 100

            st.subheader("📅 Attendance Summary")
            st.metric("Attendance Percentage", f"{attendance_percent:.2f} %")

            # Pie chart for attendance
            fig2, ax2 = plt.subplots()
            ax2.pie(
                [present_days, total_days - present_days],
                labels=["Present", "Absent"],
                autopct="%1.1f%%",
                startangle=90,
                colors=["#4CAF50", "#FF7043"]
            )
            ax2.set_title("Attendance Overview")
            st.pyplot(fig2)
        else:
            st.info("No attendance data found for this student.")
