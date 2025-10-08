from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS feedback
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  email TEXT,
                  course TEXT,
                  rating INTEGER,
                  comments TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']
    rating = request.form['rating']
    comments = request.form['comments']

    if name == '' or email == '' or course == '' or rating == '':
        return render_template('index.html', message="Please fill all fields!")

    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute("INSERT INTO feedback (name,email,course,rating,comments) VALUES (?,?,?,?,?)",
              (name, email, course, rating, comments))
    conn.commit()
    conn.close()

    return render_template('success.html', name=name)

@app.route('/admin')
def admin():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute("SELECT * FROM feedback")
    data = c.fetchall()
    conn.close()
    return render_template('admin.html', feedbacks=data)

if __name__ == '__main__':
    app.run(debug=True)
