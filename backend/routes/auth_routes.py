from flask import Blueprint, request, jsonify, current_app
from controllers.auth_controller import register, login
import random
from flask_mail import Mail, Message
from database.db import users_collection
from werkzeug.security import generate_password_hash

# Blueprint
auth_bp = Blueprint('auth', __name__)

# Temporary OTP storage (email -> otp)
otp_storage = {}

# ---------------- REGISTER ----------------
@auth_bp.route('/register', methods=['POST'])
def register_user():
    return register(request.get_json())


# ---------------- LOGIN ----------------
@auth_bp.route('/login', methods=['POST'])
def login_user():
    return login(request.get_json())


# ---------------- SEND OTP (FORGOT PASSWORD) ----------------
@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    data = request.get_json()
    email = data.get("email")

    if not email:
        return jsonify({"message": "Email is required"}), 400

    # Generate OTP
    otp = str(random.randint(100000, 999999))
    otp_storage[email] = otp

    # Setup mail
    mail = Mail(current_app)

    msg = Message(
        subject="Your OTP Code",
        sender=current_app.config['MAIL_USERNAME'],
        recipients=[email]
    )

    msg.body = f"Your OTP for password reset is: {otp}"

    try:
        mail.send(msg)
        print(f"OTP for {email}: {otp}")  # DEBUG (check terminal)

        return jsonify({
            "message": "OTP sent successfully to your email"
        })

    except Exception as e:
        print("MAIL ERROR:", e)
        return jsonify({
            "message": "Failed to send OTP",
            "error": str(e)
        }), 500


# ---------------- RESET PASSWORD ----------------
@auth_bp.route('/reset-password', methods=['POST'])
def reset_password():
    data = request.get_json()

    email = data.get("email")
    otp = data.get("otp")
    new_password = data.get("newPassword")

    if not email or not otp or not new_password:
        return jsonify({"message": "All fields are required"}), 400

    if otp_storage.get(email) != otp:
        return jsonify({"message": "Invalid OTP"}), 400

    try:
        # 🔥 HASH PASSWORD
        hashed_password = generate_password_hash(new_password)

        # 🔥 UPDATE DATABASE
        users_collection.update_one(
            {"email": email},
            {"$set": {"password": hashed_password}}
        )

        # REMOVE OTP
        otp_storage.pop(email, None)

        return jsonify({
            "message": "Password reset successful ✅"
        })

    except Exception as e:
        print("RESET ERROR:", e)
        return jsonify({
            "message": "Error resetting password"
        }), 500