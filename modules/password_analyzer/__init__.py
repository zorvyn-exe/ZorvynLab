from flask import Blueprint, request, jsonify
from core.utils import log_event

password_bp = Blueprint('password', __name__, url_prefix='/password')

@password_bp.route('/', methods=['POST'])
def analyze_password():
    try:
        data = request.get_json()
        password = data.get('password', '')

        # Simple entropy calculation: length * 5 capped at 100
        entropy = min(len(password) * 5, 100)

        # Weak if <8 chars or all lowercase
        weak = len(password) < 8 or password.islower()

        if weak:
            log_event('ALERT', f"Weak password detected: {password}")

        return jsonify({'entropy': entropy, 'weak': weak})
    except Exception as e:
        log_event('ALERT', f"Error analyzing password: {str(e)}")
        return jsonify({'entropy': 0, 'weak': True, 'error': str(e)}), 500
