from classes.person import Person

from modules.medicine import (
    add_medicine,
    search_medicine,
    search_by_name,
    update_price,
    update_stock,
    delete_medicine,
    medicine_exists,
    total_medicines,
    view_all_medicines,
)


class Pharmacist(Person):

    def __init__(self, username, password):
        super().__init__(username, password, "Pharmacist")


    def add_new_medicine(
        self,
        medicine_id,
        name,
        category,
        price,
        stock,
        expiry_date,
        supplier,
    ):
        return add_medicine(
            medicine_id,
            name,
            category,
            price,
            stock,
            expiry_date,
            supplier,
        )

    def search_medicine_by_id(self, medicine_id):
        return search_medicine(medicine_id)

    def search_medicine_by_name(self, name):
        return search_by_name(name)

    def update_medicine_price(self, medicine_id, new_price):
        return update_price(medicine_id, new_price)

    def update_medicine_stock(self, medicine_id, quantity):
        return update_stock(medicine_id, quantity)

    def delete_medicine(self, medicine_id):
        return delete_medicine(medicine_id)

    def medicine_exists(self, medicine_id):
        return medicine_exists(medicine_id)

    def total_medicines(self):
        return total_medicines()

    def view_medicines(self):
        view_all_medicines()


    def view_profile(self):
        self.display_info()


    def __str__(self):
        return f"Pharmacist(username='{self.username}')"

    def __repr__(self):
        return (
            f"Pharmacist("
            f"username='{self.username}', "
            f"role='{self.role}')"
        )