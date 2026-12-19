import pytest
from app.employee import add_employee, list_employees, employees


def setup_function():
    employees.clear()


def test_add_employee():
    result = add_employee("Rahul", "DevOps")

    assert result == {
        "name": "Rahul",
        "department": "DevOps"
    }


def test_list_employees():
    add_employee("Amit", "QA")

    result = list_employees()

    assert len(result) == 1
    assert result[0]["name"] == "Amit"


def test_empty_employee_name():
    with pytest.raises(ValueError):
        add_employee("", "DevOps")


def test_empty_department():
    with pytest.raises(ValueError):
        add_employee("Rahul", "")


def test_employee_whitespace():
    result = add_employee(" Rahul ", " DevOps ")

    assert result["name"] == "Rahul"
    assert result["department"] == "DevOps"
