from file_handler import load_data, save_data

EMPLOYEE_FILE = "data/employees.json"


def get_all_employees():
    return load_data(EMPLOYEE_FILE)


def add_employee(username, password, role):
    employees = load_data(EMPLOYEE_FILE)

    for employee in employees:
        if employee["username"] == username:
            return False

    new_employee = {
        "username": username,
        "password": password,
        "role": role
    }

    employees.append(new_employee)
    save_data(EMPLOYEE_FILE, employees)

    return True


def remove_employee(username):
    employees = load_data(EMPLOYEE_FILE)

    for employee in employees:
        if employee["username"] == username:
            employees.remove(employee)
            save_data(EMPLOYEE_FILE, employees)
            return True

    return False


def search_employee(username):
    employees = load_data(EMPLOYEE_FILE)

    for employee in employees:
        if employee["username"] == username:
            return employee

    return None


def update_employee_role(username, new_role):
    employees = load_data(EMPLOYEE_FILE)

    for employee in employees:
        if employee["username"] == username:
            employee["role"] = new_role
            save_data(EMPLOYEE_FILE, employees)
            return True

    return False


def reset_employee_password(username, new_password):
    employees = load_data(EMPLOYEE_FILE)

    for employee in employees:
        if employee["username"] == username:
            employee["password"] = new_password
            save_data(EMPLOYEE_FILE, employees)
            return True

    return False

def employee_exists(username):
    employees = load_data(EMPLOYEE_FILE)

    for employee in employees:
        if employee["username"] == username:
            return True

    return False


def total_employees():
    employees = load_data(EMPLOYEE_FILE)
    return len(employees)


def view_all_employees():
    employees = load_data(EMPLOYEE_FILE)

    if not employees:
        print("\nNo employees found.\n")
        return

    print("\n========== EMPLOYEE LIST ==========\n")

    for index, employee in enumerate(employees, start=1):
        print(f"Employee {index}")
        print(f"Username : {employee['username']}")
        print(f"Role     : {employee['role']}")
        print("-" * 35)