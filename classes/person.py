class Person:

    def __init__(self, username, password, role):
        self.username = username
        self.password = password
        self.role = role
        self.is_logged_in = False

    def get_username(self):
        return self.username

    def get_password(self):
        return self.password

    def get_role(self):
        return self.role

    def set_username(self, new_username):
        self.username = new_username

    def set_password(self, new_password):
        self.password = new_password

    def set_role(self, new_role):
        self.role = new_role


    def login(self):
        self.is_logged_in = True

    def logout(self):
        self.is_logged_in = False

    def is_active(self):
        return self.is_logged_in


    def check_password(self, password):
        return self.password == password

    def update_profile(self, username=None, password=None):
        if username:
            self.username = username

        if password:
            self.password = password


    def display_info(self):
        print("-" * 35)
        print("Employee Information")
        print("-" * 35)
        print(f"Username : {self.username}")
        print(f"Role     : {self.role}")
        print(f"Status   : {'Logged In' if self.is_logged_in else 'Logged Out'}")
        print("-" * 35)

    def __str__(self):
        return f"{self.role}({self.username})"

    def __repr__(self):
        return f"Person(username='{self.username}', role='{self.role}')"