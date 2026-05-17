from flask import Blueprint, request, jsonify, current_app
from controllers.user_controller import get_profile, update_profile
from database.db import users_collection, history_collection
import jwt

user_bp = Blueprint("user", __name__)


@user_bp.route("/profile", methods=["GET"])
def profile():
    return get_profile()

@user_bp.route("/profile", methods=["PUT"])
def update():
    return update_profile()


@user_bp.route("/delete", methods=["DELETE"])
def delete_user():
    try:
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"error": "Token missing"}), 401

        token = auth_header.split(" ")[1]

        # 🔥 FIXED
        data = jwt.decode(token, current_app.config["SECRET_KEY"], algorithms=["HS256"])
        email = data.get("email")

        if not email:
            return jsonify({"error": "Invalid token"}), 401

        # 🔥 DELETE USER
        users_collection.delete_one({"email": email})

        # 🔥 DELETE HISTORY
        history_collection.delete_many({"email": email})

        return jsonify({"message": "Account deleted permanently ✅"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500