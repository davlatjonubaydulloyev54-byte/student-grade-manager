def add_grade(grades, student, score):
    grades[student] = score
    return grades

def delete_grade(grades, student):
    grades.pop(student, None)
    return grades

def average_grade(grades):
    return sum(grades.values()) / len(grades) if grades else 0.0
