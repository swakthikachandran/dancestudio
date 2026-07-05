DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS dance_styles;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS attendance;
DROP TABLE IF EXISTS fees;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);

CREATE TABLE dance_styles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    style_name TEXT UNIQUE NOT NULL,
    description TEXT,
    fee_per_month REAL NOT NULL
);

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    age INTEGER,
    contact_number TEXT,
    email TEXT,
    date_joined DATE DEFAULT (date('now')),
    dance_style_id INTEGER,
    FOREIGN KEY (dance_style_id) REFERENCES dance_styles (id)
);

CREATE TABLE attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    attendance_date DATE DEFAULT (date('now')),
    status TEXT CHECK( status IN ('Present', 'Absent') ) NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students (id)
);

CREATE TABLE fees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    amount_paid REAL NOT NULL,
    payment_date DATE DEFAULT (date('now')),
    month_covered TEXT,
    FOREIGN KEY (student_id) REFERENCES students (id)
);

-- Seed Data
INSERT INTO users (username, password) VALUES ('swakthika', 'swakthika17'); -- In a real app, hash this!
INSERT INTO dance_styles (style_name, fee_per_month) VALUES ('Ballet', 100.0);
INSERT INTO dance_styles (style_name, fee_per_month) VALUES ('Hip Hop', 80.0);
INSERT INTO dance_styles (style_name, fee_per_month) VALUES ('Contemporary', 90.0);
