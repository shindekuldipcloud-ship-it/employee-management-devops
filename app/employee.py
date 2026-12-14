employees = []

def add_employee(name, department):
    employee = {
        "name": name,
        "department": department
    }

    employees.append(employee)
    return employee

def list_employees():
    return employees
