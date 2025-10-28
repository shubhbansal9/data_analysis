from flask import Blueprint, request, jsonify
from app.services import auth_service
from app.utils.logger import log_info, log_error

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Simple login endpoint"""
    try:
        data = request.get_json()
        phone_number = data.get('phone_number')
        password = data.get('password')
        
        if not phone_number:
            return jsonify({'error': 'Phone number is required'}), 400
        
        result = auth_service.simple_login(phone_number, password)
        
        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 401
    except Exception as e:
        log_error("Login endpoint error", e)
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/user/<int:cust_id>', methods=['GET'])
def get_user(cust_id):
    """Get user details"""
    try:
        user = auth_service.get_user_by_id(cust_id)
        if user:
            return jsonify(user), 200
        return jsonify({'error': 'User not found'}), 404
    except Exception as e:
        log_error(f"Error fetching user {cust_id}", e)
        return jsonify({'error': str(e)}), 500