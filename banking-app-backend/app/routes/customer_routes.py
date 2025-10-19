from flask import Blueprint, request, jsonify
from app.services import customer_service

customer_bp = Blueprint('customers', __name__)

@customer_bp.route('/customers', methods=['GET'])
def get_customers():
    """Get all customers"""
    try:
        customers = customer_service.get_all_customers()
        return jsonify(customers), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@customer_bp.route('/customers/<int:cust_id>', methods=['GET'])
def get_customer(cust_id):
    """Get customer by ID"""
    try:
        customer = customer_service.get_customer_by_id(cust_id)
        if customer:
            return jsonify(customer), 200
        return jsonify({'error': 'Customer not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@customer_bp.route('/customers', methods=['POST'])
def create_customer():
    """Create a new customer"""
    try:
        data = request.get_json()
        
        # Validation
        required_fields = ['customer_name', 'phone_number', 'location']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        customer = customer_service.create_customer(data)
        return jsonify(customer), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@customer_bp.route('/customers/<int:cust_id>', methods=['PUT'])
def update_customer(cust_id):
    """Update customer information"""
    try:
        data = request.get_json()
        customer = customer_service.update_customer(cust_id, data)
        if customer:
            return jsonify(customer), 200
        return jsonify({'error': 'Customer not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@customer_bp.route('/customers/<int:cust_id>', methods=['DELETE'])
def delete_customer(cust_id):
    """Delete a customer"""
    try:
        success = customer_service.delete_customer(cust_id)
        if success:
            return jsonify({'message': 'Customer deleted successfully'}), 200
        return jsonify({'error': 'Customer not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500