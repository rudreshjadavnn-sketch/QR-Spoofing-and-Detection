from flask import Blueprint
from controllers.scan_controller import scan_qr

scan_bp = Blueprint('scan', __name__)

@scan_bp.route('/', methods=['POST'])
def scan():
    return scan_qr()