from grades import add_grade, average_grade, delete_grade

def test_add_and_average_grade():
    data = {}
    add_grade(data, "Ali", 90.0)
    add_grade(data, "Vali", 80.0)
    assert average_grade(data) == 85.0

def test_delete_grade():
    data = {"Ali": 90.0}
    delete_grade(data, "Ali")
    assert "Ali" not in data
