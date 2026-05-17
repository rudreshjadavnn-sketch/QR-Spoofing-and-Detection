from database.db import users_collection
from werkzeug.security import check_password_hash
import jwt
import datetime
from flask import jsonify, current_app
from werkzeug.security import generate_password_hash


# REGISTER
def register(data):

    if not data:
        return jsonify({"error": "Invalid request"}), 400

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    # ✅ VALIDATION
    if not username or not email or not password:
        return jsonify({"error": "All fields required"}), 400

    # ✅ CHECK EXIST
    if users_collection.find_one({"email": email}):
        return jsonify({"error": "User already exists ❌"}), 400

    # ✅ HASH PASSWORD
    hashed_password = generate_password_hash(password)

    users_collection.insert_one({
        "username": username,
        "email": email,
        "password": hashed_password
    })

    return jsonify({"message": "Registered Successfully ✅"}), 200

# LOGIN
def login(data):
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    user = users_collection.find_one({"email": email})

    if not user:
        return jsonify({"error": "User not found"}), 404

    # 🔥 FIX: USE WERKZEUG
    if not check_password_hash(user["password"], password):
        return jsonify({"error": "Incorrect password"}), 401

    # 🔐 CREATE JWT TOKEN
    token = jwt.encode({
        "email": user["email"],
        "username": user["username"],
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }, current_app.config["SECRET_KEY"], algorithm="HS256")

    return jsonify({
        "token": token,
        "username": user["username"]
    }), 200
