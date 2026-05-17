from flask import request, jsonify, current_app   # ✅ ADD current_app
from services.qr_decoder import decode_qr
from services.security_check import check_security
from services.ai_detector import ai_detect
from models.history_model import save_history
from saved_model.predict import predict_url
from datetime import datetime
import os
import time
import jwt


def scan_qr():
    file = request.files['file']

    # ✅ DEFINE UPLOAD FOLDER INSIDE FUNCTION
    UPLOAD_FOLDER = os.path.join(current_app.root_path, "static", "uploads")

    # ✅ create uploads folder if not exists
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    # ✅ unique filename (IMPORTANT)
    filename = str(int(time.time())) + "_" + file.filename

    # ✅ save file
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    # decode qr
    qr_data = decode_qr(file_path)

    if not qr_data:
        return jsonify({"error": "QR not detected ❌"})

    status, reasons = check_security(qr_data)
    status_ml = predict_url(qr_data)   # ✅ ADD THIS
    confidence = ai_detect(qr_data)
    save_flag = request.form.get("saveHistory", "true") == "true"

    # 🔥 FINAL DECISION LOGIC
    if status == "Unsafe ❌" or status_ml == "Unsafe":
        final_status = "Unsafe ❌"

    elif confidence < 50:
        final_status = "Suspicious ⚠️"

    else:
        final_status = "Safe ✅"

    result = final_status   # only status

    # ✅ SAVE HISTORY
    if save_flag:

        # GET TOKEN
        auth_header = request.headers.get("Authorization")

        if auth_header:

            if auth_header.startswith("Bearer "):
                token = auth_header.split(" ")[1]
            else:
                token = auth_header

            # DECODE TOKEN
            decoded = jwt.decode(
                token,
                current_app.config["SECRET_KEY"],
                algorithms=["HS256"]
            )

            # GET EMAIL
            user_email = decoded.get("email")

        else:
            user_email = "guest"

        # SAVE HISTORY
        save_history(
            user_email,
            qr_data,
            result,
            confidence,
            f"/static/uploads/{filename}",
            datetime.now()
        )

    return jsonify({
        "qr_data": qr_data,
        "status": status,
        "confidence": confidence,
        "reasons": reasons
    })