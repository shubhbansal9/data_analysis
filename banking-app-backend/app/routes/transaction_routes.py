from flask import Blueprint, request, jsonify, send_file
from app.services import transaction_service, auth_service
from app.utils.logger import log_info, log_error
from datetime import datetime
import io

transaction_bp = Blueprint('transactions', __name__)

@transaction_bp.route('/transactions/<int:cust_id>', methods=['GET'])
def get_transactions(cust_id):
    """Get customer transactions"""
    try:
        transactions = transaction_service.get_customer_transactions(cust_id)
        return jsonify(transactions), 200
    except Exception as e:
        log_error(f"Error fetching transactions for {cust_id}", e)
        return jsonify({'error': str(e)}), 500

@transaction_bp.route('/transactions', methods=['POST'])
def create_transaction():
    """Create new transaction"""
    try:
        data = request.get_json()
        
        required_fields = ['cust_id', 'transaction_type', 'amount']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        transaction = transaction_service.create_transaction(data)
        if transaction:
            return jsonify(transaction), 201
        return jsonify({'error': 'Failed to create transaction'}), 500
    except Exception as e:
        log_error("Error creating transaction", e)
        return jsonify({'error': str(e)}), 500

@transaction_bp.route('/bank-statement/<int:cust_id>', methods=['GET'])
def get_bank_statement(cust_id):
    """Get bank statement"""
    try:
        account_id = request.args.get('account_id')
        statement = transaction_service.generate_bank_statement(cust_id, account_id)
        
        if statement:
            return jsonify(statement), 200
        return jsonify({'error': 'Failed to generate statement'}), 500
    except Exception as e:
        log_error(f"Error generating statement for {cust_id}", e)
        return jsonify({'error': str(e)}), 500

@transaction_bp.route('/bank-statement/<int:cust_id>/download', methods=['GET'])
def download_bank_statement(cust_id):
    """Download bank statement as text file"""
    try:
        account_id = request.args.get('account_id')
        statement = transaction_service.generate_bank_statement(cust_id, account_id)
        
        if not statement:
            return jsonify({'error': 'Failed to generate statement'}), 500
        
        # Get user details
        user = auth_service.get_user_by_id(cust_id)
        
        # Create statement text
        statement_text = f"""
================================================================================
                          SECUREBANK
                          BANK STATEMENT
================================================================================

Customer Name: {user.get('customer_name', 'N/A')}
Customer ID: {cust_id}
Phone: {user.get('phone_number', 'N/A')}
Email: {user.get('email', 'N/A')}
Location: {user.get('location', 'N/A')}
Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

================================================================================
                          TRANSACTION HISTORY
================================================================================

{'Date & Time':<25} {'Type':<15} {'Amount':<15} {'Description'}
{'-'*80}
"""
        
        for trans in statement['transactions']:
            date_str = trans['transaction_date'][:19] if trans.get('transaction_date') else 'N/A'
            trans_type = trans.get('transaction_type', 'N/A')
            amount = f"₹{trans.get('amount', 0):,.2f}"
            desc = trans.get('description', 'N/A')
            statement_text += f"{date_str:<25} {trans_type:<15} {amount:<15} {desc}\n"
        
        summary = statement['summary']
        statement_text += f"""
{'-'*80}
                          SUMMARY
{'-'*80}
Total Transactions: {summary['transaction_count']}
Total Deposits:     ₹{summary['total_deposits']:,.2f}
Total Withdrawals:  ₹{summary['total_withdrawals']:,.2f}
Net Change:         ₹{summary['net_change']:,.2f}

================================================================================
                    Thank you for banking with us!
================================================================================
"""
        
        # Create file-like object
        statement_file = io.BytesIO(statement_text.encode('utf-8'))
        statement_file.seek(0)
        
        log_info(f"Bank statement downloaded", cust_id)
        
        return send_file(
            statement_file,
            mimetype='text/plain',
            as_attachment=True,
            download_name=f'bank_statement_{cust_id}_{datetime.now().strftime("%Y%m%d")}.txt'
        )
    except Exception as e:
        log_error(f"Error downloading statement for {cust_id}", e)
        return jsonify({'error': str(e)}), 500