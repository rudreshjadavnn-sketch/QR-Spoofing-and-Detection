from flask import request, jsonify
from database.db import users_collection
import jwt

SECRET_KEY = "my_super_secure_secret_key_123456"

def get_profile():
    token = request.headers.get("Authorization")

    if not token:
        return jsonify({"error": "Token missing"}), 401

    try:
        # ✅ Handle "Bearer token"
        if token.startswith("Bearer "):
            token = token.split(" ")[1]

        data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        email = data["email"]

        user = users_collection.find_one({"email": email})

        if not user:
            return jsonify({"error": "User not found"}), 404

        return jsonify({
            "username": user.get("username", ""),
            "email": user.get("email", "")
        })

    except jwt.ExpiredSignatureError:
        return jsonify({"error": "Token expired"}), 401

    except jwt.InvalidTokenError:
        return jsonify({"error": "Invalid token"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500
def update_profile():
    token = request.headers.get("Authorization")
    data_req = request.json

    if not token:
        return jsonify({"error": "Token missing"}), 401

    try:
        # handle Bearer token
        if token.startswith("Bearer "):
            token = token.split(" ")[1]

        data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        email = data["email"]

        users_collection.update_one(
            {"email": email},
            {"$set": {
                "username": data_req["username"],
                "email": data_req["email"]
            }}
        )

        return jsonify({"message": "Profile updated"})

    except Exception as e:
        return jsonify({"error": str(e)}), 400