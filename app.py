
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# DATABASE

def init_db():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''

        CREATE TABLE IF NOT EXISTS appointments(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            phone TEXT,
            date TEXT,
            problem TEXT

        )

    ''')

    conn.commit()
    conn.close()

init_db()

# HOME PAGE

@app.route('/')
def home():

    return render_template('index.html')

# APPOINTMENT

@app.route('/appointment', methods=['POST'])

def appointment():

    name = request.form['name']
    phone = request.form['phone']
    date = request.form['date']
    problem = request.form['problem']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''

        INSERT INTO appointments(name, phone, date, problem)
        VALUES(?,?,?,?)

    ''',(name, phone, date, problem))

    conn.commit()
    conn.close()

    return redirect('/')

# ADMIN PANEL

@app.route('/admin')

def admin():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM appointments')

    data = cursor.fetchall()

    conn.close()

    return render_template('admin.html', data=data)

# RUN

if __name__ == '__main__':
    app.run(debug=True)