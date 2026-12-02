from flask import Flask, render_template_string, request, redirect
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status

app = Flask(__name__)

students = []

@app.context_processor
def utility_processor():
    def count_students():
        return len(students)

    def average_grade():
        if not students:
            return 0
        total_grade = sum(student['grade'] for student in students)
        average_grade = total_grade / len(students)
        return f"Average Grade: {average_grade:.2f}"

    def highest_grade():
        if not students:
            return 0
        highest_grade = max(student['grade'] for student in students)
        return f"Highest Grade: {highest_grade}"

    def passed_students():
        passed = [student for student in students if get_status(student['grade']) == 'Passed']
        return f"Passed Students: {len(passed)}"

    def failed_students():
        failed = [student for student in students if get_status(student['grade']) == 'Failed']
        return f"Failed Students: {len(failed)}"

    return dict(count_students=count_students, average_grade=average_grade, highest_grade=highest_grade, passed_students=passed_students, failed_students=failed_students)

@app.route('/')
def index():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student['id'] }}</td>
                    <td>{{ student['name'] }}</td>
                    <td>{{ student['grade'] }}</td>
                    <td><a href="/delete/{{ student['id'] }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
            <h2>Statistics</h2>
            {{ count_students() }}
            {{ average_grade() }}
            {{ highest_grade() }}
            {{ passed_students() }}
            {{ failed_students() }}
        </body>
        </html>
    ''')

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = request.form['grade']
    try:
        grade = float(grade)
        if not is_valid_grade(grade):
            return "Error: Grade must be between 0 and 100."
        students.append({'id': len(students) + 1, 'name': name, 'grade': grade})
    except ValueError:
        return "Error: Grade must be a number."
    return redirect('/')

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
