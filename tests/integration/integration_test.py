# integration_test.py
import attendance_app
import pandas as pd

def test_db_connection():
    conn = attendance_app.get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT DATABASE();")
    db_name = cursor.fetchone()[0]
    conn.close()
    assert db_name == "epic1"

def test_get_courses_integration():
    df = attendance_app.get_courses()
    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    assert "course_name" in df.columns

def test_get_students_integration():
    courses = attendance_app.get_courses()
    course_id = int(courses.iloc[0]["id"])
    df = attendance_app.get_students(course_id)
    assert isinstance(df, pd.DataFrame)
    assert "name" in df.columns

def test_save_and_fetch_attendance_integration():
    records = {2: "Present", 3: "Absent"}
    attendance_app.save_attendance(1, 1, records)
    df = attendance_app.fetch_attendance(1)
    assert isinstance(df, pd.DataFrame)
    assert "status" in df.columns
    assert not df.empty
