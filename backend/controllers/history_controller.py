from database.db import history_collection
from flask import jsonify

def get_history():
    data = list(history_collection.find({}, {"_id": 0}))
    return jsonify(data)