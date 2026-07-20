from file_handler import load_data

EMPLOYEE_FILE = "data/employees.json"
MEDICINE_FILE = "data/medicines.json"
SUPPLIER_FILE = "data/suppliers.json"
BILL_FILE = "data/bills.json"


def total_employees():
    employees = load_data(EMPLOYEE_FILE)
    return len(employees)


def total_medicines():
    medicines = load_data(MEDICINE_FILE)
    return len(medicines)


def total_suppliers():
    suppliers = load_data(SUPPLIER_FILE)
    return len(suppliers)


def total_bills():
    bills = load_data(BILL_FILE)
    return len(bills)


def total_sales():
    bills = load_data(BILL_FILE)

    total = 0

    for bill in bills:
        total += bill["total"]

    return total


def inventory_value():
    medicines = load_data(MEDICINE_FILE)

    value = 0

    for medicine in medicines:
        value += medicine["price"] * medicine["stock"]

    return value


def low_stock_report(limit=10):
    medicines = load_data(MEDICINE_FILE)

    result = []

    for medicine in medicines:
        if medicine["stock"] <= limit:
            result.append(medicine)

    return result


def employee_report():
    employees = load_data(EMPLOYEE_FILE)

    if not employees:
        print("No Employees Found")
        return

    print("\n========== EMPLOYEE REPORT ==========\n")

    for employee in employees:
        print(f"Username : {employee['username']}")
        print(f"Role     : {employee['role']}")
        print("-" * 35)


def medicine_report():
    medicines = load_data(MEDICINE_FILE)

    if not medicines:
        print("No Medicines Found")
        return

    print("\n========== MEDICINE REPORT ==========\n")

    for medicine in medicines:
        print(f"ID       : {medicine['medicine_id']}")
        print(f"Name     : {medicine['name']}")
        print(f"Stock    : {medicine['stock']}")
        print(f"Price    : ₹{medicine['price']}")
        print("-" * 35)


def supplier_report():
    suppliers = load_data(SUPPLIER_FILE)

    if not suppliers:
        print("No Suppliers Found")
        return

    print("\n========== SUPPLIER REPORT ==========\n")

    for supplier in suppliers:
        print(f"Supplier ID : {supplier['supplier_id']}")
        print(f"Name        : {supplier['name']}")
        print(f"Phone       : {supplier['phone']}")
        print("-" * 35)


def sales_report():
    bills = load_data(BILL_FILE)

    if not bills:
        print("No Sales Available")
        return

    print("\n========== SALES REPORT ==========\n")

    for bill in bills:
        print(f"Bill ID   : {bill['bill_id']}")
        print(f"Customer  : {bill['customer_name']}")
        print(f"Total     : ₹{bill['total']}")
        print("-" * 35)


def pharmacy_summary():
    print("\n========== PHARMACY SUMMARY ==========\n")

    print(f"Total Employees : {total_employees()}")
    print(f"Total Medicines : {total_medicines()}")
    print(f"Total Suppliers : {total_suppliers()}")
    print(f"Total Bills     : {total_bills()}")
    print(f"Inventory Value : ₹{inventory_value()}")
    print(f"Total Sales     : ₹{total_sales()}")

    print("\n=====================================\n")