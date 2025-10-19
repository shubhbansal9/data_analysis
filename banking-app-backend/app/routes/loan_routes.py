from flask import Blueprint, request, jsonify
from app.services import loan_service

loan_bp = Blueprint('loans', __name__)

@loan_bp.route('/loans', methods=['GET'])
def get_loans():
    """Get all loans or loans by customer ID"""
    try:
        cust_id = request.args.get('cust_id', type=int)
        if cust_id:
            loans = loan_service.get_loans_by_customer(cust_id)
        else:
            loans = loan_service.get_all_loans()
        return jsonify(loans), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@loan_bp.route('/loans/<string:loan_number>', methods=['GET'])
def get_loan(loan_number):
    """Get loan by number"""
    try:
        loan = loan_service.get_loan_by_number(loan_number)
        if loan:
            return jsonify(loan), 200
        return jsonify({'error': 'Loan not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@loan_bp.route('/loans', methods=['POST'])
def create_loan():
    """Create a new loan"""
    try:
        data = request.get_json()
        
        # Validation
        required_fields = ['cust_id', 'loan_type', 'amount']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        loan = loan_service.create_loan(data)
        return jsonify(loan), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@loan_bp.route('/loans/<string:loan_number>', methods=['PUT'])
def update_loan(loan_number):
    """Update loan information"""
    try:
        data = request.get_json()
        loan = loan_service.update_loan(loan_number, data)
        if loan:
            return jsonify(loan), 200
        return jsonify({'error': 'Loan not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@loan_bp.route('/loans/<string:loan_number>', methods=['DELETE'])
def delete_loan(loan_number):
    """Delete a loan"""
    try:
        success = loan_service.delete_loan(loan_number)
        if success:
            return jsonify({'message': 'Loan deleted successfully'}), 200
        return jsonify({'error': 'Loan not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500