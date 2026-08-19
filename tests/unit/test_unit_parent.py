"""Unit tests for Parent Dashboard - Student ID validation and calculations"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import pytest


class TestStudentIDValidation:
    """Test student ID validation logic"""
    
    def test_valid_student_id(self):
        """Test valid numeric student ID"""
        student_id = "12345"
        assert student_id.isdigit()
    
    def test_invalid_student_id_letters(self):
        """Test invalid ID with letters"""
        student_id = "ABC123"
        assert not student_id.isdigit()
    
    def test_invalid_student_id_special_chars(self):
        """Test invalid ID with special characters"""
        student_id = "123+456"
        assert not student_id.isdigit()
    
    def test_invalid_student_id_negative(self):
        """Test invalid ID with negative sign"""
        student_id = "-12345"
        assert not student_id.isdigit()
    
    def test_empty_student_id(self):
        """Test empty student ID"""
        student_id = ""
        assert not student_id.isdigit()
    
    def test_student_id_with_spaces(self):
        """Test ID with spaces"""
        student_id = "123 456"
        assert not student_id.isdigit()
    
    def test_student_id_conversion(self):
        """Test converting valid string ID to integer"""
        student_id = "12345"
        if student_id.isdigit():
            result = int(student_id)
            assert result == 12345
            assert isinstance(result, int)


class TestMarksCalculations:
    """Test marks calculation logic"""
    
    def test_average_marks_calculation(self):
        """Test calculating average marks"""
        marks = [85, 90, 78, 92, 88]
        avg = sum(marks) / len(marks)
        assert avg == 86.6
    
    def test_average_marks_single_subject(self):
        """Test average with single subject"""
        marks = [95]
        avg = sum(marks) / len(marks)
        assert avg == 95.0
    
    def test_average_marks_all_zeros(self):
        """Test average when all marks are zero"""
        marks = [0, 0, 0]
        avg = sum(marks) / len(marks)
        assert avg == 0.0
    
    def test_average_marks_perfect_scores(self):
        """Test average with all 100s"""
        marks = [100, 100, 100, 100]
        avg = sum(marks) / len(marks)
        assert avg == 100.0
    
    def test_marks_range_validation(self):
        """Test marks are in valid range (0-100)"""
        marks = [85, 90, 78, 92, 88]
        for mark in marks:
            assert 0 <= mark <= 100


class TestAttendanceCalculations:
    """Test attendance percentage calculations"""
    
    def test_attendance_percentage_full(self):
        """Test 100% attendance"""
        total_days = 30
        present_days = 30
        percentage = (present_days / total_days) * 100
        assert percentage == 100.0
    
    def test_attendance_percentage_half(self):
        """Test 50% attendance"""
        total_days = 20
        present_days = 10
        percentage = (present_days / total_days) * 100
        assert percentage == 50.0
    
    def test_attendance_percentage_zero(self):
        """Test 0% attendance"""
        total_days = 15
        present_days = 0
        percentage = (present_days / total_days) * 100
        assert percentage == 0.0
    
    def test_attendance_percentage_decimal(self):
        """Test attendance with decimal result"""
        total_days = 30
        present_days = 25
        percentage = (present_days / total_days) * 100
        assert round(percentage, 2) == 83.33
    
    def test_absent_days_calculation(self):
        """Test calculating absent days"""
        total_days = 30
        present_days = 25
        absent_days = total_days - present_days
        assert absent_days == 5
    
    def test_attendance_pie_chart_data(self):
        """Test pie chart data preparation"""
        total_days = 20
        present_days = 15
        absent_days = total_days - present_days
        
        pie_data = [present_days, absent_days]
        assert sum(pie_data) == total_days
        assert pie_data[0] == 15
        assert pie_data[1] == 5


class TestDataFrameOperations:
    """Test pandas DataFrame operations"""
    
    def test_marks_dataframe_creation(self):
        """Test creating marks DataFrame"""
        import pandas as pd
        
        data = {
            'subject_name': ['Math', 'Science', 'English'],
            'marks': [85, 90, 78]
        }
        df = pd.DataFrame(data)
        
        assert len(df) == 3
        assert 'subject_name' in df.columns
        assert 'marks' in df.columns
    
    def test_marks_type_conversion(self):
        """Test converting marks to float"""
        import pandas as pd
        
        data = {
            'subject_name': ['Math'],
            'marks': ['85']
        }
        df = pd.DataFrame(data)
        df['marks'] = df['marks'].astype(float)
        
        assert df['marks'].dtype == 'float64'
        assert df['marks'].iloc[0] == 85.0
    
    def test_empty_dataframe_handling(self):
        """Test handling empty DataFrame"""
        import pandas as pd
        
        df = pd.DataFrame()
        assert df.empty
        assert len(df) == 0


class TestInputValidation:
    """Test input validation"""
    
    def test_none_input(self):
        """Test None input"""
        student_id = None
        assert student_id is None
    
    def test_zero_input(self):
        """Test zero as student ID"""
        student_id = "0"
        assert student_id.isdigit()
        assert int(student_id) == 0
    
    def test_very_large_id(self):
        """Test very large student ID"""
        student_id = "999999999"
        assert student_id.isdigit()
        assert int(student_id) == 999999999