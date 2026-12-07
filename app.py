from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory storage for student grades
grades = {}

@app.route('/')
def index():
    return render_template('index.html', grades=grades)

@app.route('/add', methods=['POST'])
def add_grade():
    student = request.form['student']
    grade = request.form['grade']
    grades[student] = grade
    return redirect(url_for('index'))

@app.route('/delete/<student>')
def delete_grade(student):
    if student in grades:
        del grades[student]
    return redirect(url_for('index'))

@app.route('/api/students')
def api_students():
    return jsonify(list(grades.keys()))

if __name__ == '__main__':
    app.run(debug=True)
