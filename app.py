from authentication import login, register, logout

from classes.admin import Admin
from classes.pharmacist import Pharmacist
from classes.cashier import Cashier
from classes.inventory_manager import InventoryManager


def admin_menu(admin):
    while True:
        print("\n========== ADMIN MENU ==========")
        print("1. View Employees")
        print("2. Total Employees")
        print("3. View Profile")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            admin.view_all_employees()

        elif choice == "2":
            print("Total Employees:", admin.total_employees())

        elif choice == "3":
            admin.view_profile()

        elif choice == "4":
            logout()
            break

        else:
            print("Invalid Choice")


def pharmacist_menu(pharmacist):
    while True:
        print("\n========== PHARMACIST MENU ==========")
        print("1. View Medicines")
        print("2. Total Medicines")
        print("3. View Profile")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            pharmacist.view_medicines()

        elif choice == "2":
            print("Total Medicines:", pharmacist.total_medicines())

        elif choice == "3":
            pharmacist.view_profile()

        elif choice == "4":
            logout()
            break

        else:
            print("Invalid Choice")


def cashier_menu(cashier):
    while True:
        print("\n========== CASHIER MENU ==========")
        print("1. View Bills")
        print("2. Total Sales")
        print("3. View Profile")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            cashier.view_all_bills()

        elif choice == "2":
            print("Total Sales:", cashier.total_sales())

        elif choice == "3":
            cashier.view_profile()

        elif choice == "4":
            logout()
            break

        else:
            print("Invalid Choice")


def inventory_menu(manager):
    while True:
        print("\n===== INVENTORY MANAGER MENU =====")
        print("1. Inventory Report")
        print("2. Inventory Value")
        print("3. View Profile")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.inventory_report()

        elif choice == "2":
            print("Inventory Value:", manager.inventory_value())

        elif choice == "3":
            manager.view_profile()

        elif choice == "4":
            logout()
            break

        else:
            print("Invalid Choice")


def main():
    while True:

        print("\n====== PHARMACY MANAGEMENT SYSTEM ======")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            username = input("Username: ")
            password = input("Password: ")

            user = login(username, password)

            if user is None:
                print("Invalid Username or Password")
                continue

            role = user["role"]

            if role == "Admin":
                admin = Admin(username, password)
                admin_menu(admin)

            elif role == "Pharmacist":
                pharmacist = Pharmacist(username, password)
                pharmacist_menu(pharmacist)

            elif role == "Cashier":
                cashier = Cashier(username, password)
                cashier_menu(cashier)

            elif role == "Inventory Manager":
                manager = InventoryManager(username, password)
                inventory_menu(manager)

        elif choice == "2":

            username = input("Username: ")
            password = input("Password: ")
            role = input("Role: ")

            if register(username, password, role):
                print("Registration Successful")
            else:
                print("Username already exists")

        elif choice == "3":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    main()