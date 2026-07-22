from classes.person import Person
from modules.employee import (
    add_employee,
    remove_employee,
    search_employee,
    update_employee_role,
    reset_employee_password,
    employee_exists,
    total_employees,
    view_all_employees
)

class Admin(Person):

    def __init__(self, username, password):
        super().__init__(username, password, "Admin")

    def add_employee(self, username, password, role):
        return add_employee(username, password, role)

    def remove_employee(self, username):
        return remove_employee(username)

    def search_employee(self, username):
        return search_employee(username)

    def update_employee_role(self, username, new_role):
        return update_employee_role(username, new_role)

    def reset_employee_password(self, username, new_password):
        return reset_employee_password(username, new_password)

    def employee_exists(self, username):
        return employee_exists(username)

    def total_employees(self):
        return total_employees()

    def view_all_employees(self):
        view_all_employees()

    def view_profile(self):
        print("\n========== ADMIN PROFILE ==========")
        print(f"Username : {self.username}")
        print(f"Role     : {self.role}")

    def __str__(self):
        return f"Admin(username='{self.username}')"

    def __repr__(self):
        return f"Admin(username='{self.username}', role='{self.role}')"