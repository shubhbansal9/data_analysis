from app import db
from app.models import Transaction, Account
from app.utils.logger import log_info, log_error
import os
from datetime import datetime, timedelta
import random

USE_DATABASE = os.getenv('USE_DATABASE', 'False').lower() == 'true'

def get_customer_transactions(cust_id):
    """Get all transactions for a customer"""
    try:
        if USE_DATABASE:
            transactions = Transaction.query.filter_by(cust_id=cust_id).order_by(Transaction.transaction_date.desc()).all()
            log_info(f"Fetched {len(transactions)} transactions", cust_id)
            return [t.to_dict() for t in transactions]
        else:
            # Mock transactions for demo
            mock_transactions = [
                {
                    'transaction_id': 1,
                    'cust_id': cust_id,
                    'account_id': '12545665',
                    'transaction_type': 'Deposit',
                    'amount': 10000,
                    'description': 'Salary Credit',
                    'transaction_date': (datetime.now() - timedelta(days=5)).isoformat()
                },
                {
                    'transaction_id': 2,
                    'cust_id': cust_id,
                    'account_id': '12545665',
                    'transaction_type': 'Withdrawal',
                    'amount': 2000,
                    'description': 'ATM Withdrawal',
                    'transaction_date': (datetime.now() - timedelta(days=3)).isoformat()
                },
                {
                    'transaction_id': 3,
                    'cust_id': cust_id,
                    'account_id': '12545665',
                    'transaction_type': 'Deposit',
                    'amount': 5000,
                    'description': 'Check Deposit',
                    'transaction_date': (datetime.now() - timedelta(days=1)).isoformat()
                }
            ]
            return mock_transactions
    except Exception as e:
        log_error(f"Error fetching transactions for customer {cust_id}", e)
        return []

def create_transaction(data):
    """Create a new transaction"""
    try:
        if USE_DATABASE:
            transaction = Transaction(
                cust_id=data['cust_id'],
                account_id=data.get('account_id'),
                transaction_type=data['transaction_type'],
                amount=data['amount'],
                description=data.get('description', '')
            )
            db.session.add(transaction)
            
            # Update account balance if account_id provided
            if data.get('account_id'):
                account = Account.query.get(data['account_id'])
                if account:
                    if data['transaction_type'] == 'Deposit':
                        account.balance += data['amount']
                    elif data['transaction_type'] == 'Withdrawal':
                        account.balance -= data['amount']
            
            db.session.commit()
            log_info(f"Transaction created: {transaction.transaction_type} - ₹{transaction.amount}", data['cust_id'])
            return transaction.to_dict()
        return None
    except Exception as e:
        log_error("Error creating transaction", e, data.get('cust_id'))
        db.session.rollback()
        return None

def generate_bank_statement(cust_id, account_id=None):
    """Generate bank statement data"""
    try:
        transactions = get_customer_transactions(cust_id)
        
        if account_id:
            transactions = [t for t in transactions if t.get('account_id') == account_id]
        
        # Calculate summary
        deposits = sum(t['amount'] for t in transactions if t['transaction_type'] == 'Deposit')
        withdrawals = sum(t['amount'] for t in transactions if t['transaction_type'] == 'Withdrawal')
        
        log_info(f"Generated bank statement with {len(transactions)} transactions", cust_id)
        
        return {
            'transactions': transactions,
            'summary': {
                'total_deposits': deposits,
                'total_withdrawals': withdrawals,
                'net_change': deposits - withdrawals,
                'transaction_count': len(transactions)
            }
        }
    except Exception as e:
        log_error(f"Error generating bank statement for customer {cust_id}", e)
        return None