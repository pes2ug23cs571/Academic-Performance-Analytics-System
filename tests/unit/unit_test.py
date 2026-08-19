# unit_test.py
import pytest
from unittest.mock import patch, MagicMock
import attendance_app
from datetime import date

# Mock DB connection
@patch("attendance_app.get_conn")
def test_get_courses(mock_conn):
    mock_cursor = MagicMock()
    mock_conn.return_value.cursor.return_value = mock_cursor
    mock_conn.return_value.is_connected.return_value = True

    # Mock pandas read_sql
    with patch("attendance_app.pd.read_sql") as mock_read:
        mock_read.return_value = MagicMock()
        attendance_app.get_courses()
        mock_read.assert_called_once()

@patch("attendance_app.get_conn")
def test_save_attendance(mock_conn):
    mock_cursor = MagicMock()
    mock_conn.return_value.cursor.return_value = mock_cursor

    records = {2: "Present", 3: "Absent"}
    attendance_app.save_attendance(1, 1, records)

    # Ensure SQL insert executed twice
    assert mock_cursor.execute.call_count == 2
    mock_conn.return_value.commit.assert_called_once()
    mock_conn.return_value.close.assert_called_once()

@patch("attendance_app.get_conn")
def test_fetch_attendance(mock_conn):
    with patch("attendance_app.pd.read_sql") as mock_read:
        mock_read.return_value = MagicMock()
        attendance_app.fetch_attendance(1)
        mock_read.assert_called_once()
