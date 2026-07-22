from file_handler import load_data, save_data

MEDICINE_FILE = "data/medicines.json"


def get_all_medicines():
    return load_data(MEDICINE_FILE)



def add_medicine(medicine_id, name, category, price, stock, expiry_date, supplier):

    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:
        if medicine["medicine_id"] == medicine_id:
            return False

    new_medicine = {
        "medicine_id": medicine_id,
        "name": name,
        "category": category,
        "price": price,
        "stock": stock,
        "expiry_date": expiry_date,
        "supplier": supplier
    }

    medicines.append(new_medicine)

    save_data(MEDICINE_FILE, medicines)

    return True



def search_medicine(medicine_id):

    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:
        if medicine["medicine_id"] == medicine_id:
            return medicine

    return None



def search_by_name(name):

    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:
        if medicine["name"].lower() == name.lower():
            return medicine

    return None


def update_price(medicine_id, new_price):

    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:

        if medicine["medicine_id"] == medicine_id:

            medicine["price"] = new_price

            save_data(MEDICINE_FILE, medicines)

            return True

    return False



def update_stock(medicine_id, quantity):

    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:

        if medicine["medicine_id"] == medicine_id:

            medicine["stock"] = quantity

            save_data(MEDICINE_FILE, medicines)

            return True

    return False



def delete_medicine(medicine_id):

    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:

        if medicine["medicine_id"] == medicine_id:

            medicines.remove(medicine)

            save_data(MEDICINE_FILE, medicines)

            return True

    return False



def medicine_exists(medicine_id):

    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:

        if medicine["medicine_id"] == medicine_id:

            return True

    return False



def total_medicines():

    medicines = load_data(MEDICINE_FILE)

    return len(medicines)



def view_all_medicines():

    medicines = load_data(MEDICINE_FILE)

    if not medicines:
        print("\nNo Medicines Available\n")
        return

    print("\n=========== MEDICINES ===========\n")

    for medicine in medicines:

        print(f"ID       : {medicine['medicine_id']}")
        print(f"Name     : {medicine['name']}")
        print(f"Category : {medicine['category']}")
        print(f"Price    : ₹{medicine['price']}")
        print(f"Stock    : {medicine['stock']}")
        print(f"Expiry   : {medicine['expiry_date']}")
        print(f"Supplier : {medicine['supplier']}")
        print("-" * 40)