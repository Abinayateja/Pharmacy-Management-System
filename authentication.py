from file_handler import load_data,save_data

def register(username, password, role):
    users = load_data("data/users.json")
    for user in users:
        if user["username"] == username:
            return False
    new_user = {
        "username": username,
        "password": password,
        "role": role
    }
    users.append(new_user)
    save_data("data/users.json", users)
    employees = load_data("data/employees.json")

    employees.append({
        "username": username,
        "password": password,
        "role": role
    })

    save_data("data/employees.json", employees)

    return True

def login(username, password):
    users = load_data("data/users.json")

    for user in users:
        if user["username"] == username:
            if user["password"] == password:
                return user

    return None

def logout():
    print("Logged out successfully.")
    return None

def change_password(username, old_password, new_password):
    users = load_data("data/users.json")

    for user in users:
        if user["username"] == username:
            if user["password"] == old_password:
                user["password"] = new_password

                save_data("data/users.json", users)

                return True

    return False