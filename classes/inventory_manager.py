from classes.person import Person

from modules.inventory import (
    add_stock,
    reduce_stock,
    low_stock_medicines,
    out_of_stock,
    inventory_report,
    inventory_value,
    total_stock
)


class InventoryManager(Person):

    def __init__(self, username, password):
        super().__init__(username, password, "Inventory Manager")

    def add_stock(self, medicine_id, quantity):
        return add_stock(medicine_id, quantity)

    def reduce_stock(self, medicine_id, quantity):
        return reduce_stock(medicine_id, quantity)

    def low_stock(self):
        return low_stock_medicines()

    def out_of_stock(self):
        return out_of_stock()

    def inventory_report(self):
        inventory_report()

    def inventory_value(self):
        return inventory_value()

    def total_stock(self):
        return total_stock()

    def view_profile(self):
        self.display_info()

    def __str__(self):
        return f"InventoryManager(username='{self.username}')"

    def __repr__(self):
        return (
            f"InventoryManager("
            f"username='{self.username}', "
            f"role='{self.role}')"
        )