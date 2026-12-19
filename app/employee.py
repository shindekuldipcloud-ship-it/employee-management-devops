employees = []

def add_employee(name, department):

    if not name or not name.strip():
        raise ValueError("Employee name cannot be empty")

    if not department or not department.strip():
        raise ValueError("Department cannot be empty")

    employee = {
        "name": name.strip(),
        "department": department.strip()
    }

    employees.append(employee)
    return employee

def list_employees():
    return employees
