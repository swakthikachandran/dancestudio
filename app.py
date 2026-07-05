from flask import Flask, render_template, request, redirect, url_for, flash, session
from database import get_db_connection, init_db
import functools

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_demo_only' # Change this for production

# Initialize DB on first run logic handled via command line usually, but for simplicity:
# Ensure DB exists
try:
    init_db()
except Exception as e:
    print(f"DB Init Warning: {e}")

def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return view(**kwargs)
    return wrapped_view

@app.route('/', methods=('GET', 'POST'))
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()

        if user is None:
            flash('Incorrect username.')
        elif user['password'] != password: # Plain text for this mini-project as requested ("simple")
            flash('Incorrect password.')
        else:
            session.clear()
            session['user_id'] = user['id']
            return redirect(url_for('dashboard'))

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db_connection()
    student_count = conn.execute('SELECT COUNT(*) FROM students').fetchone()[0]
    style_count = conn.execute('SELECT COUNT(*) FROM dance_styles').fetchone()[0]
    recent_attendance = conn.execute('''
        SELECT s.full_name, a.status, a.attendance_date 
        FROM attendance a 
        JOIN students s ON a.student_id = s.id 
        ORDER BY a.attendance_date DESC LIMIT 5
    ''').fetchall()
    conn.close()
    return render_template('dashboard.html', student_count=student_count, style_count=style_count, recent_attendance=recent_attendance)

@app.route('/students', methods=('GET', 'POST'))
@login_required
def students():
    conn = get_db_connection()
    if request.method == 'POST':
        if 'add_student' in request.form:
            full_name = request.form['full_name']
            age = request.form['age']
            style_id = request.form['style_id']
            conn.execute('INSERT INTO students (full_name, age, dance_style_id) VALUES (?, ?, ?)',
                         (full_name, age, style_id))
            conn.commit()
            flash('Student added successfully!')
            
    students = conn.execute('''
        SELECT s.*, d.style_name 
        FROM students s 
        LEFT JOIN dance_styles d ON s.dance_style_id = d.id
    ''').fetchall()
    styles = conn.execute('SELECT * FROM dance_styles').fetchall()
    conn.close()
    return render_template('students.html', students=students, styles=styles)

@app.route('/styles', methods=('GET', 'POST'))
@login_required
def styles():
    conn = get_db_connection()
    if request.method == 'POST':
        name = request.form['style_name']
        fee = request.form['fee']
        desc = request.form['description']
        try:
            conn.execute('INSERT INTO dance_styles (style_name, fee_per_month, description) VALUES (?, ?, ?)',
                         (name, fee, desc))
            conn.commit()
            flash('Dance Style added!')
        except:
            flash('Error: Style name might already exist.')

    styles = conn.execute('SELECT * FROM dance_styles').fetchall()
    conn.close()
    return render_template('styles.html', styles=styles)

@app.route('/attendance', methods=('GET', 'POST'))
@login_required
def attendance():
    conn = get_db_connection()
    if request.method == 'POST':
        student_id = request.form['student_id']
        status = request.form['status']
        date = request.form['date']
        conn.execute('INSERT INTO attendance (student_id, status, attendance_date) VALUES (?, ?, ?)',
                     (student_id, status, date))
        conn.commit()
        flash('Attendance Recorded!')

    students = conn.execute('SELECT * FROM students').fetchall()
    attendance_records = conn.execute('''
        SELECT a.*, s.full_name 
        FROM attendance a 
        JOIN students s ON a.student_id = s.id 
        ORDER BY a.attendance_date DESC
    ''').fetchall()
    conn.close()
    return render_template('attendance.html', students=students, records=attendance_records)

@app.route('/fees', methods=('GET', 'POST'))
@login_required
def fees():
    conn = get_db_connection()
    if request.method == 'POST':
        student_id = request.form['student_id']
        amount = request.form['amount']
        month = request.form['month']
        conn.execute('INSERT INTO fees (student_id, amount_paid, month_covered) VALUES (?, ?, ?)',
                     (student_id, amount, month))
        conn.commit()
        flash('Fee Payment Recorded!')

    students = conn.execute('SELECT * FROM students').fetchall()
    fee_records = conn.execute('''
        SELECT f.*, s.full_name 
        FROM fees f 
        JOIN students s ON f.student_id = s.id 
        ORDER BY f.payment_date DESC
    ''').fetchall()
    conn.close()
    return render_template('fees.html', students=students, records=fee_records)

if __name__ == '__main__':
    app.run(debug=True)
    