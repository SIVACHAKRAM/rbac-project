from werkzeug.security import generate_password_hash, check_password_hash

# In-memory user store
users_db = []

class User:
    def __init__(self, email, password, role):
        self.id = len(users_db) + 1
        self.email = email
        self.password_hash = generate_password_hash(password)
        self.role = role

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
