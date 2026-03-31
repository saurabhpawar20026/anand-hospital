from flask import Flask, render_template, request, url_for
import sqlite3

app = Flask(__name__)

# Database banane ka function
def init_db():
    conn = sqlite3.connect('appointments.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS appointments 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, dept TEXT, date TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/book', methods=['POST'])
def book():
    name = request.form.get('name')
    dept = request.form.get('dept')
    date = request.form.get('date')

    # Data save karna
    conn = sqlite3.connect('appointments.db')
    c = conn.cursor()
    c.execute("INSERT INTO appointments (name, dept, date) VALUES (?, ?, ?)", (name, dept, date))
    conn.commit()
    conn.close()

    return f"<h1>Thank you, {name}!</h1><p>Aapka appointment {dept} ke liye save ho gaya hai.</p><a href='/'>Back to Home</a>"

if __name__ == '__main__':
    init_db()
    app.run(debug=True)