from flask import Flask, session, render_template, request, redirect, url_for
import sqlite3


app = Flask(__name__)
# This secret key acts as the lock to encrypt your browser sessions!
app.secret_key = 'super_secret_cafe_key_change_this_later'

def get_db_connection():
    # Tell Flask EXACTLY where the database lives on PythonAnywhere:
    conn = sqlite3.connect('/home/berknatozan/savor.db')
    conn.row_factory = sqlite3.Row
    return conn
    return conn
    conn.row_factory = sqlite3.Row
    return conn

# 1. Public Customer Route (Supports filtering by category in the URL!)
@app.route('/')
def index():
    category_filter = request.args.get('category')
    conn = get_db_connection()

    if category_filter and category_filter != 'All':
        items = conn.execute('SELECT * FROM menu WHERE category = ?', (category_filter,)).fetchall()
    else:
        items = conn.execute('SELECT * FROM menu').fetchall()

    conn.close()
    return render_template('index.html', items=items, active_category=category_filter or 'All')

# 2. Admin Route: View the form AND save new menu items!
@app.route('/admin', methods=('GET', 'POST'))

def admin():
    # --- THE SECURITY GUARD ---
    # If they do not have the logged_in wristband, kick them to the login page!
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    # --------------------------


    if request.method == 'POST':
        # Grab what the user typed into the web form
        name = request.form['name']
        category = request.form['category']
        price = request.form['price']
        description = request.form['description']

        # Save it permanently into SQLite
        conn = get_db_connection()
        conn.execute('INSERT INTO menu (name, category, price, description) VALUES (?, ?, ?, ?)',
                     (name, category, price, description))
        conn.commit()
        conn.close()

        # Redirect back to the homepage so they can see their new dish live!
        return redirect(url_for('index'))

    return render_template('admin.html')
# Route for the Secret Login Screen
@app.route('/login', methods=('GET', 'POST'))
def login():
    error = None
    if request.method == 'POST':
        # Check if the PIN code they typed matches our secret cafe PIN
        if request.form['pin'] == 'savor123':
            session['logged_in'] = True  # Give them the digital wristband!
            return redirect(url_for('admin'))
        else:
            error = 'Incorrect PIN code. Please try again.'

    return render_template('login.html', error=error)

# Route to Logout and remove the wristband
@app.route('/logout')
def logout():
    session.clear()  # Destroy the session wristband
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)