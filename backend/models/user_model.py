from database.db import users_collection

def get_user(email):
    return users_collection.find_one({"email": email})