from classes.person import Person

from modules.billing import (
    create_bill,
    search_bill,
    total_sales,
    view_all_bills
)


class Cashier(Person):

    def __init__(self, username, password):
        super().__init__(username, password, "Cashier")

    def create_new_bill(self, customer_name, items, discount=0):
        return create_bill(customer_name, items, discount)

    def search_bill(self, bill_id):
        return search_bill(bill_id)

    def view_all_bills(self):
        view_all_bills()

    def total_sales(self):
        return total_sales()

    def view_profile(self):
        self.display_info()

    def print_bill(self, bill_id):
        bill = search_bill(bill_id)

        if not bill:
            print("Bill not found.")
            return

        print("\n" + "=" * 50)
        print("        PHARMACY MANAGEMENT SYSTEM")
        print("=" * 50)
        print(f"Bill ID      : {bill['bill_id']}")
        print(f"Customer     : {bill['customer_name']}")
        print("-" * 50)

        for item in bill["items"]:
            print(
                f"{item['name']} "
                f"x{item['quantity']} "
                f"₹{item['amount']}"
            )

        print("-" * 50)
        print(f"Subtotal     : ₹{bill['subtotal']}")
        print(f"Discount     : {bill['discount']}%")
        print(f"GST          : {bill['gst']}%")
        print(f"Grand Total  : ₹{bill['total']}")
        print("=" * 50)

    def __str__(self):
        return f"Cashier(username='{self.username}')"

    def __repr__(self):
        return (
            f"Cashier("
            f"username='{self.username}', "
            f"role='{self.role}')"
        )