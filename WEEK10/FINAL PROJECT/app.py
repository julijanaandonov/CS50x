from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import sqlite3
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.secret_key = 'jules_nails_cs50_secret_2025'
app.config['DATABASE'] = 'salon.db'

def get_db_connection():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            duration INTEGER NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            description TEXT
        )
    ''')

    conn.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            customer_email TEXT NOT NULL,
            customer_phone TEXT NOT NULL,
            service_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT DEFAULT 'confirmed',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (service_id) REFERENCES services (id)
        )
    ''')

    services_count = conn.execute('SELECT COUNT(*) FROM services').fetchone()[0]
    if services_count == 0:
        default_services = [
            ('Gelish Manicure', 60, 25.00, 'Professional gel polish application'),
            ('Nail Correction', 90, 35.00, 'Fix broken or damaged nails'),
            ('Nail Extensions', 120, 45.00, 'Acrylic or gel extensions'),
            ('Nail Art', 30, 15.00, 'Creative nail designs'),
            ('Pedicure', 75, 30.00, 'Foot care and polish')
        ]
        conn.executemany(
            'INSERT INTO services (name, duration, price, description) VALUES (?, ?, ?, ?)',
            default_services
        )

    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = get_db_connection()
    services = conn.execute('SELECT * FROM services LIMIT 3').fetchall()
    conn.close()
    return render_template('index.html', services=services)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    conn = get_db_connection()
    services = conn.execute('SELECT * FROM services').fetchall()
    conn.close()
    return render_template('services.html', services=services)

@app.route('/book', methods=['GET', 'POST'])
def book():
    conn = get_db_connection()
    services = conn.execute('SELECT * FROM services').fetchall()
    conn.close()

    today = datetime.now().date()
    available_dates = [(today + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(1, 8)]

    if request.method == 'POST':
        try:
            customer_name = request.form['name']
            customer_email = request.form['email']
            customer_phone = request.form['phone']
            service_id = request.form['service']
            date = request.form['date']
            time = request.form['time']

            if not is_time_available(date, time, service_id):
                flash('This time slot is already booked. Please choose another time.', 'error')
                return render_template('book.html',
                                    services=services,
                                    available_dates=available_dates,
                                    form_data=request.form)

            conn = get_db_connection()
            conn.execute('''
                INSERT INTO bookings (customer_name, customer_email, customer_phone, service_id, date, time)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (customer_name, customer_email, customer_phone, service_id, date, time))

            booking_id = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
            conn.commit()

            booking = conn.execute('''
                SELECT b.*, s.name as service_name, s.duration, s.price
                FROM bookings b
                JOIN services s ON b.service_id = s.id
                WHERE b.id = ?
            ''', (booking_id,)).fetchone()
            conn.close()

            session['recent_booking'] = booking_id
            flash('Reservation successfully submitted!', 'success')
            return redirect(url_for('confirmation', booking_id=booking_id))

        except Exception as e:
            flash(f'Error submitting reservation: {str(e)}', 'error')
            return render_template('book.html',
                                services=services,
                                available_dates=available_dates,
                                form_data=request.form)

    return render_template('book.html',
                         services=services,
                         available_dates=available_dates,
                         form_data=None)

@app.route('/confirmation/<int:booking_id>')
def confirmation(booking_id):
    conn = get_db_connection()
    booking = conn.execute('''
        SELECT b.*, s.name as service_name, s.duration, s.price
        FROM bookings b
        JOIN services s ON b.service_id = s.id
        WHERE b.id = ?
    ''', (booking_id,)).fetchone()
    conn.close()

    if not booking:
        flash('Reservation not found.', 'error')
        return redirect(url_for('index'))

    return render_template('confirmation.html', booking=booking)

@app.route('/api/available-times/<date>')
def get_available_times(date):
    try:
        available_times = calculate_available_times(date)
        return jsonify({'available_times': available_times})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

def calculate_available_times(date):
    conn = get_db_connection()

    bookings = conn.execute('''
        SELECT b.time, s.duration
        FROM bookings b
        JOIN services s ON b.service_id = s.id
        WHERE b.date = ? AND b.status = "confirmed"
    ''', (date,)).fetchall()

    start_hour = 8
    end_hour = 17
    time_slots = []

    for hour in range(start_hour, end_hour):
        time_slots.append(f"{hour:02d}:00")

    booked_slots = set()
    for booking in bookings:
        booked_time = booking['time']
        booked_slots.add(booked_time)

    available_slots = [slot for slot in time_slots if slot not in booked_slots]
    conn.close()

    return available_slots

def is_time_available(date, time, service_id):
    conn = get_db_connection()

    existing_booking = conn.execute('''
        SELECT id FROM bookings
        WHERE date = ? AND time = ? AND status = "confirmed"
    ''', (date, time)).fetchone()

    conn.close()
    return existing_booking is None

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        password = request.form['password']

        if password == 'JulesNails2025':
            session['admin_logged_in'] = True
            flash('Successfully logged in!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Incorrect password. Please try again.', 'error')

    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))

    conn = get_db_connection()

    date_filter = request.args.get('date', '')
    status_filter = request.args.get('status', '')

    query = '''
        SELECT b.*, s.name as service_name, s.duration, s.price
        FROM bookings b
        JOIN services s ON b.service_id = s.id
        WHERE 1=1
    '''
    params = []

    if date_filter:
        query += ' AND b.date = ?'
        params.append(date_filter)

    if status_filter:
        query += ' AND b.status = ?'
        params.append(status_filter)

    query += ' ORDER BY b.date, b.time'

    bookings = conn.execute(query, params).fetchall()

    total_bookings = conn.execute('SELECT COUNT(*) FROM bookings').fetchone()[0]
    today = datetime.now().date().strftime('%Y-%m-%d')
    today_bookings = conn.execute(
        'SELECT COUNT(*) FROM bookings WHERE date = ?', (today,)
    ).fetchone()[0]

    revenue_result = conn.execute('''
        SELECT SUM(s.price) as total_revenue
        FROM bookings b
        JOIN services s ON b.service_id = s.id
        WHERE b.status = "confirmed"
    ''').fetchone()
    total_revenue = revenue_result['total_revenue'] or 0

    conn.close()

    return render_template('admin_dashboard.html',
                         bookings=bookings,
                         total_bookings=total_bookings,
                         today_bookings=today_bookings,
                         total_revenue=total_revenue,
                         date_filter=date_filter,
                         status_filter=status_filter)

@app.route('/admin/booking/<int:booking_id>/update', methods=['POST'])
def update_booking_status(booking_id):
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Not authorized'}), 401

    new_status = request.json.get('status')
    if new_status not in ['confirmed', 'completed', 'cancelled']:
        return jsonify({'error': 'Invalid status'}), 400

    conn = get_db_connection()
    conn.execute(
        'UPDATE bookings SET status = ? WHERE id = ?',
        (new_status, booking_id)
    )
    conn.commit()
    conn.close()

    return jsonify({'success': True})

@app.route('/admin/logout')
def admin_logout():
    session.clear()
    flash('Successfully logged out!', 'success')
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

with app.app_context():
    if not os.path.exists(app.config['DATABASE']):
        print("Creating new database...")
    init_db()
    print("Database initialized successfully")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
