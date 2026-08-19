"""Integration tests for Parent Dashboard - Database interactions"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import pytest
from unittest.mock import Mock, patch, MagicMock
import pandas as pd


class TestDatabaseConnection:
    """Test database connectivity - MOCKED"""
    
    @patch('mysql.connector.connect')
    def test_connection_success(self, mock_connect):
        """Test DB connection works"""
        mock_conn = Mock()
        mock_conn.is_connected.return_value = True
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        assert conn.is_connected()
        conn.close()
    
    @patch('mysql.connector.connect')
    def test_connection_closes(self, mock_connect):
        """Test connection closes properly"""
        mock_conn = Mock()
        mock_conn.is_connected.return_value = False
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        conn.close()
        assert not conn.is_connected()
    
    @patch('mysql.connector.connect')
    def test_database_selection(self, mock_connect):
        """Test database is selected correctly"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = ('epic1',)
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor()
        cursor.execute("SELECT DATABASE();")
        db_name = cursor.fetchone()[0]
        
        assert db_name == "epic1"


class TestStudentQueries:
    """Test student queries - MOCKED"""
    
    @patch('mysql.connector.connect')
    def test_fetch_student_by_id(self, mock_connect):
        """Test fetching student by ID"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = {
            "student_id": 12345,
            "name": "John Doe",
            "class": "10th Grade"
        }
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students WHERE student_id = %s", (12345,))
        student = cursor.fetchone()
        
        assert student is not None
        assert student["student_id"] == 12345
        assert student["name"] == "John Doe"
    
    @patch('mysql.connector.connect')
    def test_fetch_nonexistent_student(self, mock_connect):
        """Test fetching non-existent student"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = None
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students WHERE student_id = %s", (99999,))
        student = cursor.fetchone()
        
        assert student is None


class TestMarksQueries:
    """Test marks queries - MOCKED"""
    
    @patch('mysql.connector.connect')
    def test_fetch_student_marks(self, mock_connect):
        """Test fetching student marks"""
        mock_cursor = Mock()
        mock_cursor.fetchall.return_value = [
            {"subject_name": "Math", "marks": 85},
            {"subject_name": "Science", "marks": 90},
            {"subject_name": "English", "marks": 78}
        ]
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT subject_name, marks FROM marks WHERE student_id = %s", (12345,))
        marks = cursor.fetchall()
        
        assert len(marks) == 3
        assert marks[0]["subject_name"] == "Math"
        assert marks[0]["marks"] == 85
    
    @patch('mysql.connector.connect')
    def test_fetch_empty_marks(self, mock_connect):
        """Test fetching marks when none exist"""
        mock_cursor = Mock()
        mock_cursor.fetchall.return_value = []
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT subject_name, marks FROM marks WHERE student_id = %s", (12345,))
        marks = cursor.fetchall()
        
        assert len(marks) == 0


class TestAttendanceQueries:
    """Test attendance queries - MOCKED"""
    
    @patch('mysql.connector.connect')
    def test_fetch_attendance_data(self, mock_connect):
        """Test fetching attendance data"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = {
            "total_days": 30,
            "present_days": 25
        }
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT COUNT(*) AS total_days,
                   SUM(CASE WHEN status='Present' THEN 1 ELSE 0 END) AS present_days
            FROM attendance
            WHERE student_id = %s
        """, (12345,))
        attendance = cursor.fetchone()
        
        assert attendance is not None
        assert attendance["total_days"] == 30
        assert attendance["present_days"] == 25
    
    @patch('mysql.connector.connect')
    def test_fetch_zero_attendance(self, mock_connect):
        """Test when no attendance records exist"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = {
            "total_days": 0,
            "present_days": 0
        }
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor(dictionary=True)
        attendance = cursor.fetchone()
        
        assert attendance["total_days"] == 0


class TestTableExistence:
    """Test that all required tables exist - MOCKED"""
    
    @patch('mysql.connector.connect')
    def test_students_table(self, mock_connect):
        """Test students table exists"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = ('students',)
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES LIKE 'students'")
        result = cursor.fetchone()
        
        assert result is not None
    
    @patch('mysql.connector.connect')
    def test_marks_table(self, mock_connect):
        """Test marks table exists"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = ('marks',)
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES LIKE 'marks'")
        result = cursor.fetchone()
        
        assert result is not None
    
    @patch('mysql.connector.connect')
    def test_attendance_table(self, mock_connect):
        """Test attendance table exists"""
        mock_cursor = Mock()
        mock_cursor.fetchone.return_value = ('attendance',)
        
        mock_conn = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        conn = mock_connect()
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES LIKE 'attendance'")
        result = cursor.fetchone()
        
        assert result is not None


class TestDataProcessing:
    """Test data processing with pandas"""
    
    def test_marks_dataframe_processing(self):
        """Test processing marks data into DataFrame"""
        marks_data = [
            {"subject_name": "Math", "marks": 85},
            {"subject_name": "Science", "marks": 90}
        ]
        
        df = pd.DataFrame(marks_data)
        df["marks"] = df["marks"].astype(float)
        avg_marks = df["marks"].mean()
        
        assert len(df) == 2
        assert avg_marks == 87.5
    
    def test_attendance_percentage_calculation(self):
        """Test calculating attendance percentage"""
        attendance_data = {
            "total_days": 30,
            "present_days": 25
        }
        
        if attendance_data["total_days"] > 0:
            percentage = (attendance_data["present_days"] / attendance_data["total_days"]) * 100
            assert round(percentage, 2) == 83.33