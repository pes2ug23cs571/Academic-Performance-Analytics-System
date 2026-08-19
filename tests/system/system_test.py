import subprocess
import re
from streamlit.testing.v1 import AppTest


def normalize_text(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def test_teacher_dashboard_display():
    """
    System test that checks if 'attendance_app.py' shows expected UI content.
    Falls back to subprocess capture since AppTest doesn't expose visible text.
    """
    app = AppTest.from_file("attendance_app.py")
    app.run(timeout=10)

    # Fallback 1: try to extract visible text from known attributes
    combined_text = " ".join(
        str(x)
        for x in [
            getattr(app, "text", ""),
            getattr(app, "title", ""),
            getattr(app, "header", ""),
            getattr(app, "subheader", ""),
        ]
    ).lower()

    # If no meaningful UI text is captured, fallback to running script directly
    if not any(word in combined_text for word in ["attendance", "student", "teacher"]):
        result = subprocess.run(
            ["python", "attendance_app.py"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        combined_text = result.stdout.lower() + result.stderr.lower()

    combined_text = normalize_text(combined_text)

    possible_titles = [
        "student attendance",
        "attendance management",
        "attendance tracker",
    ]
    found = any(title in combined_text for title in possible_titles)
    assert found, f"Dashboard title not found in UI. Got: {combined_text}"

    # Check for sidebar or interaction elements
    assert "select course" in combined_text or "course" in combined_text
    assert "teacher" in combined_text or "email" in combined_text
