import pytest
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status

def test_calculate_average():
    assert calculate_average([]) == 0
    assert calculate_average([100]) == 100
    assert calculate_average([50, 75, 100]) == 75
    assert calculate_average([0, 0, 0]) == 0
    assert calculate_average([10, 20, 30, 40, 50]) == 30

def test_get_highest_grade():
    assert get_highest_grade([]) == 0
    assert get_highest_grade([100]) == 100
    assert get_highest_grade([50, 75, 100]) == 100
    assert get_highest_grade([0, 0, 0]) == 0
    assert get_highest_grade([10, 20, 30, 40, 50]) == 50

def test_is_valid_grade():
    assert is_valid_grade(100) == True
    assert is_valid_grade(0) == True
    assert is_valid_grade(50) == True
    assert is_valid_grade(-1) == False
    assert is_valid_grade(101) == False
    assert is_valid_grade(100.5) == False
    assert is_valid_grade('100') == False
    assert is_valid_grade(True) == False
    assert is_valid_grade(False) == False

def test_get_status():
    assert get_status(100) == "Passed"
    assert get_status(50) == "Failed"
    assert get_status(60) == "Passed"
    assert get_status(0) == "Failed"
    assert get_status(-1) == "Invalid Grade"
    assert get_status(101) == "Invalid Grade"
    assert get_status(100.5) == "Invalid Grade"
    assert get_status('100') == "Invalid Grade"
    assert get_status(True) == "Invalid Grade"
    assert get_status(False) == "Invalid Grade"

def test_calculate_average_empty_list():
    assert calculate_average([]) == 0

def test_calculate_average_single_grade():
    assert calculate_average([100]) == 100

def test_calculate_average_multiple_grades():
    assert calculate_average([50, 75, 100]) == 75

def test_calculate_average_zero_grades():
    assert calculate_average([0, 0, 0]) == 0

def test_calculate_average_boundary_values():
    assert calculate_average([10, 20, 30, 40, 50]) == 30
