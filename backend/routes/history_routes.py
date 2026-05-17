from flask import Blueprint, jsonify
from database.db import history_collection   # ✅ IMPORTANT
from bson import ObjectId
from flask import request
import jwt
from flask import current_app

history_bp = Blueprint('history', __name__)

@history_bp.route("/", methods=["GET"])
def get_history():

    try:
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"error": "Token missing"}), 401

        # ✅ FIX
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
        else:
            token = auth_header

        data = jwt.decode(
            token,
            current_app.config["SECRET_KEY"],
            algorithms=["HS256"]
        )

        email = data.get("email")

        data = list(
            history_collection.find(
                {"email": email}
            ).sort("_id", -1)
        )

        for item in data:
            item["_id"] = str(item["_id"])

            if "created_at" in item and item["created_at"]:
                try:
                    item["created_at"] = item["created_at"].isoformat()
                except:
                    item["created_at"] = None
            else:
                item["created_at"] = None

            if "image_url" not in item:
                item["image_url"] = None

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500