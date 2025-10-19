from flask import Blueprint, request, jsonify
from app.services import account_service

account_bp = Blueprint('accounts', __name__)

@account_bp.route('/accounts', methods=['GET'])
def get_accounts():
    """Get all accounts or accounts by customer ID"""
    try:
        cust_id = request.args.get('cust_id', type=int)
        if cust_id:
            accounts = account_service.get_accounts_by_customer(cust_id)
        else:
            accounts = account_service.get_all_accounts()
        return jsonify(accounts), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@account_bp.route('/accounts/<string:account_id>', methods=['GET'])
def get_account(account_id):
    """Get account by ID"""
    try:
        account = account_service.get_account_by_id(account_id)
        if account:
            return jsonify(account), 200
        return jsonify({'error': 'Account not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@account_bp.route('/accounts', methods=['POST'])
def create_account():
    """Create a new account"""
    try:
        data = request.get_json()
        
        # Validation
        required_fields = ['cust_id', 'account_type']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        account = account_service.create_account(data)
        return jsonify(account), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@account_bp.route('/accounts/<string:account_id>', methods=['PUT'])
def update_account(account_id):
    """Update account information"""
    try:
        data = request.get_json()
        account = account_service.update_account(account_id, data)
        if account:
            return jsonify(account), 200
        return jsonify({'error': 'Account not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@account_bp.route('/accounts/<string:account_id>', methods=['DELETE'])
def delete_account(account_id):
    """Delete an account"""
    try:
        success = account_service.delete_account(account_id)
        if success:
            return jsonify({'message': 'Account deleted successfully'}), 200
        return jsonify({'error': 'Account not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500