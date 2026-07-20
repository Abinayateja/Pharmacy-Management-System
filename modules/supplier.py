from file_handler import load_data, save_data

SUPPLIER_FILE = "data/suppliers.json"


def get_all_suppliers():
    return load_data(SUPPLIER_FILE)


def add_supplier(supplier_id, name, phone, email, address):
    suppliers = load_data(SUPPLIER_FILE)

    for supplier in suppliers:
        if supplier["supplier_id"] == supplier_id:
            return False

    new_supplier = {
        "supplier_id": supplier_id,
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    suppliers.append(new_supplier)

    save_data(SUPPLIER_FILE, suppliers)

    return True


def search_supplier(supplier_id):
    suppliers = load_data(SUPPLIER_FILE)

    for supplier in suppliers:
        if supplier["supplier_id"] == supplier_id:
            return supplier

    return None


def update_supplier(supplier_id, phone=None, email=None, address=None):
    suppliers = load_data(SUPPLIER_FILE)

    for supplier in suppliers:
        if supplier["supplier_id"] == supplier_id:

            if phone:
                supplier["phone"] = phone

            if email:
                supplier["email"] = email

            if address:
                supplier["address"] = address

            save_data(SUPPLIER_FILE, suppliers)

            return True

    return False


def delete_supplier(supplier_id):
    suppliers = load_data(SUPPLIER_FILE)

    for supplier in suppliers:
        if supplier["supplier_id"] == supplier_id:
            suppliers.remove(supplier)
            save_data(SUPPLIER_FILE, suppliers)
            return True

    return False


def supplier_exists(supplier_id):
    suppliers = load_data(SUPPLIER_FILE)

    for supplier in suppliers:
        if supplier["supplier_id"] == supplier_id:
            return True

    return False


def total_suppliers():
    suppliers = load_data(SUPPLIER_FILE)
    return len(suppliers)


def view_all_suppliers():
    suppliers = load_data(SUPPLIER_FILE)

    if not suppliers:
        print("No Suppliers Found")
        return

    for supplier in suppliers:

        print("=" * 40)
        print(f"Supplier ID : {supplier['supplier_id']}")
        print(f"Name        : {supplier['name']}")
        print(f"Phone       : {supplier['phone']}")
        print(f"Email       : {supplier['email']}")
        print(f"Address     : {supplier['address']}")
        print("=" * 40)