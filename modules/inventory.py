from file_handler import load_data, save_data

MEDICINE_FILE = "data/medicines.json"


def get_inventory():
    return load_data(MEDICINE_FILE)


def add_stock(medicine_id, quantity):
    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:
        if medicine["medicine_id"] == medicine_id:
            medicine["stock"] += quantity
            save_data(MEDICINE_FILE, medicines)
            return True

    return False



def reduce_stock(medicine_id, quantity):
    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:
        if medicine["medicine_id"] == medicine_id:

            if medicine["stock"] < quantity:
                return False

            medicine["stock"] -= quantity
            save_data(MEDICINE_FILE, medicines)
            return True

    return False



def low_stock_medicines(limit=10):

    medicines = load_data(MEDICINE_FILE)

    low_stock = []

    for medicine in medicines:

        if medicine["stock"] <= limit:
            low_stock.append(medicine)

    return low_stock



def out_of_stock():

    medicines = load_data(MEDICINE_FILE)

    result = []

    for medicine in medicines:

        if medicine["stock"] == 0:
            result.append(medicine)

    return result


def inventory_value():

    medicines = load_data(MEDICINE_FILE)

    total = 0

    for medicine in medicines:

        total += medicine["price"] * medicine["stock"]

    return total


def total_stock():

    medicines = load_data(MEDICINE_FILE)

    total = 0

    for medicine in medicines:
        total += medicine["stock"]

    return total


def inventory_report():

    medicines = load_data(MEDICINE_FILE)

    print("\n========== INVENTORY REPORT ==========\n")

    for medicine in medicines:

        print(f"ID       : {medicine['medicine_id']}")
        print(f"Medicine : {medicine['name']}")
        print(f"Stock    : {medicine['stock']}")
        print(f"Price    : ₹{medicine['price']}")
        print("-" * 35)

    print(f"\nTotal Medicines : {len(medicines)}")
    print(f"Total Stock     : {total_stock()}")
    print(f"Inventory Value : ₹{inventory_value()}")