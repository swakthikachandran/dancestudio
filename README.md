# Dance Class Management System

A minimalist, elegant Dance Studio Management System built with Python, Flask, and SQLite.
This project is designed to manage interactions between students, instructors (admin), and the various dance styles offered.

## Theme
- **Style**: Minimalist Black & White.
- **Font**: Inter / Modern Sans-Serif.

## Features
1. **User Authentication**: Secure login for administrators.
2. **Dashboard**: Quick overview of student counts, active styles, and recent activity.
3. **Student Management**: Enrol new students, assign them to classes, and view student lists.
4. **Class/Style Management**: Add new dance styles (e.g., Hip Hop, Ballet) and set their monthly fees.
5. **Attendance Tracking**: Mark daily attendance for students.
6. **Fee Management**: Record and track monthly fee payments.

## Database Schema
The project uses `SQLite` with the following relationships:
- **Users**: Admins who can access the system.
- **Dance Styles**: Logic categories for classes.
- **Students**: Linked to a specific 'Dance Style'.
- **Attendance**: Linked to 'Students'.
- **Fees**: Linked to 'Students'.

## Setup & Running

1. **Install Dependencies**:
   Ensure you have Python installed. You may need Flask:
   ```bash
   pip install flask
   ```

2. **Initialize Database**:
   The application will attempt to initialize the database automatically on first run, but you can force it by running:
   ```bash
   python database.py
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```

4. **Access the App**:
   Open your browser and go to `http://127.0.0.1:5000`

5. **Login Credentials**:
   - **Username**: `swakthika`
   - **Password**: `swakthika17`

## Project Structure
- `app.py`: Main application controller (Routes & Logic).
- `database.py`: Database connection and setup script.
- `schema.sql`: SQL definitions for tables.
- `static/style.css`: All styling (CSS).
- `templates/`: HTML files for each page.
