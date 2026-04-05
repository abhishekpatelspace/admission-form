from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="abhishek",
    database="college_db"
)

cursor = db.cursor()

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    course = request.form['course']
    address = request.form['address']

    query = "INSERT INTO admissions (full_name, email, phone, course, address) VALUES (%s, %s, %s, %s, %s)"
    values = (name, email, phone, course, address)

    cursor.execute(query, values)
    db.commit()

    return "Form submitted successfully!"

if __name__ == '__main__':
    app.run(debug=True)