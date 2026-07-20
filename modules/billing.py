from file_handler import load_data, save_data

MEDICINE_FILE = "data/medicines.json"
BILL_FILE = "data/bills.json"

GST = 18


def generate_bill_id():
    bills = load_data(BILL_FILE)

    if not bills:
        return 1

    return bills[-1]["bill_id"] + 1


def find_medicine(medicine_id):
    medicines = load_data(MEDICINE_FILE)

    for medicine in medicines:
        if medicine["medicine_id"] == medicine_id:
            return medicine

    return None


def create_bill(customer_name, items, discount=0):
    medicines = load_data(MEDICINE_FILE)
    bills = load_data(BILL_FILE)

    bill_items = []
    subtotal = 0

    for medicine_id, quantity in items:
        found = False

        for medicine in medicines:
            if medicine["medicine_id"] == medicine_id:
                found = True

                if medicine["stock"] < quantity:
                    return False

                amount = medicine["price"] * quantity
                subtotal += amount

                medicine["stock"] -= quantity

                bill_items.append(
                    {
                        "medicine_id": medicine_id,
                        "name": medicine["name"],
                        "price": medicine["price"],
                        "quantity": quantity,
                        "amount": amount,
                    }
                )

                break

        if not found:
            return False

    discount_amount = subtotal * discount / 100
    taxable_amount = subtotal - discount_amount
    gst_amount = taxable_amount * GST / 100
    total = taxable_amount + gst_amount

    bill = {
        "bill_id": generate_bill_id(),
        "customer_name": customer_name,
        "items": bill_items,
        "subtotal": subtotal,
        "discount": discount,
        "gst": GST,
        "total": total,
    }

    bills.append(bill)

    save_data(BILL_FILE, bills)
    save_data(MEDICINE_FILE, medicines)

    return bill


def view_all_bills():
    bills = load_data(BILL_FILE)

    if not bills:
        print("No Bills Available")
        return

    for bill in bills:
        print("=" * 50)
        print(f"Bill ID : {bill['bill_id']}")
        print(f"Customer : {bill['customer_name']}")
        print()

        for item in bill["items"]:
            print(
                f"{item['name']}  x{item['quantity']}  ₹{item['amount']}"
            )

        print()
        print(f"Subtotal : ₹{bill['subtotal']}")
        print(f"Discount : {bill['discount']}%")
        print(f"GST : {bill['gst']}%")
        print(f"Total : ₹{bill['total']}")
        print("=" * 50)


def search_bill(bill_id):
    bills = load_data(BILL_FILE)

    for bill in bills:
        if bill["bill_id"] == bill_id:
            return bill

    return None


def total_sales():
    bills = load_data(BILL_FILE)

    total = 0

    for bill in bills:
        total += bill["total"]

    return total