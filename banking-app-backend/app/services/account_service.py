from app import db
from app.models import Account
from app.utils.mock_data import mock_db
import os
import random

USE_DATABASE = os.getenv('USE_DATABASE', 'False').lower() == 'true'

def get_all_accounts():
    """Get all accounts"""
    if USE_DATABASE:
        accounts = Account.query.all()
        return [account.to_dict() for account in accounts]
    else:
        return mock_db.accounts

def get_accounts_by_customer(cust_id):
    """Get all accounts for a specific customer"""
    if USE_DATABASE:
        accounts = Account.query.filter_by(cust_id=cust_id).all()
        return [account.to_dict() for account in accounts]
    else:
        return [acc for acc in mock_db.accounts if acc['cust_id'] == cust_id]

def get_account_by_id(account_id):
    """Get account by ID"""
    if USE_DATABASE:
        account = Account.query.get(account_id)
        return account.to_dict() if account else None
    else:
        account = next((a for a in mock_db.accounts if a['account_id'] == account_id), None)
        return account

def create_account(data):
    """Create a new account"""
    if USE_DATABASE:
        # Generate account ID if not provided
        account_id = data.get('account_id', str(random.randint(10000000, 99999999)))
        
        account = Account(
            account_id=account_id,
            cust_id=data['cust_id'],
            account_type=data['account_type'],
            balance=data.get('balance', 0.0)
        )
        db.session.add(account)
        db.session.commit()
        return account.to_dict()
    else:
        new_account = {
            'account_id': data.get('account_id', mock_db.get_next_account_id()),
            'cust_id': data['cust_id'],
            'account_type': data['account_type'],
            'balance': data.get('balance', 0.0)
        }
        mock_db.accounts.append(new_account)
        return new_account

def update_account(account_id, data):
    """Update account information"""
    if USE_DATABASE:
        account = Account.query.get(account_id)
        if not account:
            return None
        
        account.account_type = data.get('account_type', account.account_type)
        account.balance = data.get('balance', account.balance)
        
        db.session.commit()
        return account.to_dict()
    else:
        account = next((a for a in mock_db.accounts if a['account_id'] == account_id), None)
        if account:
            account.update({
                'account_type': data.get('account_type', account['account_type']),
                'balance': data.get('balance', account['balance'])
            })
        return account

def delete_account(account_id):
    """Delete an account"""
    if USE_DATABASE:
        account = Account.query.get(account_id)
        if not account:
            return False
        db.session.delete(account)
        db.session.commit()
        return True
    else:
        account = next((a for a in mock_db.accounts if a['account_id'] == account_id), None)
        if account:
            mock_db.accounts.remove(account)
            return True
        return False