from database.db import history_collection

def save_history(email, qr_data, result, confidence, image_url, created_at):
    history_collection.insert_one({
        "email": email,
        "qr_data": qr_data,
        "result": result,
        "confidence": confidence,   
        "image_url": image_url,
        "created_at": created_at
    })