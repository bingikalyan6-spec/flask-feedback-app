from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/feedback')
def feedback():
    return render_template('feedback.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['feedback']

    if not name or not email or not message:
        return "<h2 style='color:red;'>All fields are required!</h2><a href='/feedback'>Go Back</a>"

    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute("INSERT INTO feedback (name, email, message) VALUES (?,?,?)",
              (name, email, message))
    conn.commit()
    conn.close()

    return "<h2>Thank you for your feedback!</h2><a href='/'>Back to Home</a>"

@app.route('/all_feedback')
def all_feedback():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute("SELECT * FROM feedback")
    data = c.fetchall()
    conn.close()

    html = "<h2>All Feedback</h2><table border='1'><tr><th>ID</th><th>Name</th><th>Email</th><th>Message</th></tr>"
    for row in data:
        html += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td></tr>"
    html += "</table><br><a href='/'>Back to Home</a>"
    return html

if __name__ == '__main__': # <-- Iddi chala important
    app.run(debug=True)