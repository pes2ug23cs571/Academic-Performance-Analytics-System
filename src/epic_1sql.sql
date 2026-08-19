-- =====================================================
-- 🧠 Unified Academic Performance System
-- Combines "school_app" + "epic1" schemas
-- Supports user stories US-001 → US-008
-- =====================================================

-- 1️⃣ Drop old tables to avoid structure conflicts
DROP DATABASE IF EXISTS epic1;

-- 2️⃣ Create fresh database
CREATE DATABASE IF NOT EXISTS epic1
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_general_ci;

USE epic1;

-- =====================================================
-- 3️⃣ USERS TABLE
-- =====================================================
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_uid VARCHAR(64) UNIQUE NOT NULL,          -- e.g. "S001", "T001", etc.
    name VARCHAR(120) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin','teacher','student','parent') DEFAULT 'student',
    is_approved BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 4️⃣ STUDENT PROFILES
-- =====================================================
CREATE TABLE student_profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    department VARCHAR(100),
    year INT,
    phone VARCHAR(15),
    address VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 5️⃣ COURSES
-- =====================================================
CREATE TABLE courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    course_code VARCHAR(50) UNIQUE NOT NULL,
    course_name VARCHAR(120) NOT NULL,
    teacher_id INT NOT NULL,
    FOREIGN KEY (teacher_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 6️⃣ STUDENT–COURSES LINK
-- =====================================================
CREATE TABLE student_courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 7️⃣ APPROVALS (Admin Control)
-- =====================================================
CREATE TABLE approvals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    admin_id INT NOT NULL,
    user_id INT NOT NULL,
    status ENUM('pending','approved','rejected') DEFAULT 'pending',
    approved_at DATETIME DEFAULT NULL,
    FOREIGN KEY (admin_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 8️⃣ ATTENDANCE RECORDS
-- =====================================================
CREATE TABLE attendance_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    teacher_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present','Absent','Late') DEFAULT 'Present',
    recorded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (teacher_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 9️⃣ ASSIGNMENTS (Teacher Upload)
-- =====================================================
CREATE TABLE assignments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    course_id INT NOT NULL,
    teacher_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    file_path VARCHAR(255),
    deadline DATE NOT NULL,
    uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id) REFERENCES courses(id),
    FOREIGN KEY (teacher_id) REFERENCES users(id)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 🔟 ASSIGNMENT SUBMISSIONS (Student Upload)
-- =====================================================
CREATE TABLE assignment_submissions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    assignment_id INT NOT NULL,
    student_id INT NOT NULL,
    submission_file VARCHAR(255),
    submitted_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (assignment_id) REFERENCES assignments(id),
    FOREIGN KEY (student_id) REFERENCES users(id)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 1️⃣1️⃣ GRADES TABLE
-- =====================================================
CREATE TABLE grades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    grade VARCHAR(5),
    percent DECIMAL(5,2),
    gpa_value DECIMAL(3,2),
    graded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_general_ci;

-- =====================================================
-- 1️⃣2️⃣ SAMPLE DATA (Optional for Testing)
-- =====================================================
INSERT INTO users (user_uid, name, email, password_hash, role, is_approved)
VALUES
('T001', 'John Smith', 'john.smith@school.com', 'pass123', 'teacher', TRUE),
('S001', 'Alice Johnson', 'alice.johnson@student.com', 'pass123', 'student', TRUE),
('S002', 'Bob Brown', 'bob.brown@student.com', 'pass123', 'student', TRUE),
('A001', 'Admin User', 'admin@school.com', 'admin123', 'admin', TRUE);

INSERT INTO courses (course_code, course_name, teacher_id)
VALUES ('CSE101', 'Computer Fundamentals', 1);

INSERT INTO student_courses (student_id, course_id)
VALUES (2, 1), (3, 1);

-- =====================================================
-- ✅ Verification Commands
-- =====================================================
SHOW TABLES;
DESCRIBE users;
