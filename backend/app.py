import sys
import os
from flask_mail import Mail
from flask import request
import jwt


# Fix import path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template
from flask_cors import CORS

# Import Blueprints
from routes.auth_routes import auth_bp
from routes.scan_routes import scan_bp
from routes.history_routes import history_bp
from routes.user_routes import user_bp


# Initialize app
app = Flask(__name__, template_folder="templates", static_folder="static")
CORS(app)
app.config["SECRET_KEY"] = "my_super_secure_secret_key_123456"
app.register_blueprint(user_bp, url_prefix="/api/user")
@app.route("/api/protected")
def protected():
    token = request.headers.get("Authorization")

    if not token:
        return {"message": "Token missing"}, 401

    try:
        data = jwt.decode(token, app.config["SECRET_KEY"], algorithms=["HS256"])
        return {"message": f"Welcome {data['username']} 🎉"}
    except:
        return {"message": "Invalid or expired token"}, 401
# -------------------- FRONTEND ROUTES --------------------
# Login page
@app.route('/')
def home():
    return render_template("login.html")

@app.route('/register')
def register_page():
    return render_template("register.html")

# Dashboard page
@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")

# History page
@app.route('/history')
def history_page():
    return render_template("history.html")

@app.route("/forgot")
def forgot():
    return render_template("forgot.html")

@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")

# -------------------- API ROUTES --------------------

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(scan_bp, url_prefix="/api/scan")
app.register_blueprint(history_bp, url_prefix="/api/history")


app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'nnrudreshjadav@gmail.com'
app.config['MAIL_PASSWORD'] = 'wkww isdt diyd kqto'

mail = Mail(app)

# -------------------- RUN APP --------------------

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)