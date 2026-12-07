import pytest
from app import app, grades

@pytest.fixture
def client():
    grades.clear()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_get_students_empty(client):
    response = client.get("/api/students")
    assert response.status_code == 200
    assert response.get_json() == []

def test_add_grade_and_get_students(client):
    response = client.post("/add", data={"student": "Ali", "grade": "90.0"})
    assert response.status_code == 302
    api_res = client.get("/api/students")
    assert api_res.status_code == 200
    assert api_res.get_json() == ["Ali"]
