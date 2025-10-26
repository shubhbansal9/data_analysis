from app import db
from app.models import Loan
from app.utils.mock_data import mock_db
import os
import random

USE_DATABASE = os.getenv('USE_DATABASE', 'False').lower() == 'true'

def get_all_loans():
    """Get all loans"""
    if USE_DATABASE:
        loans = Loan.query.all()
        return [loan.to_dict() for loan in loans]
    else:
        return mock_db.loans

def get_loans_by_customer(cust_id):
    """Get all loans for a specific customer"""
    if USE_DATABASE:
        loans = Loan.query.filter_by(cust_id=cust_id).all()
        return [loan.to_dict() for loan in loans]
    else:
        return [loan for loan in mock_db.loans if loan['cust_id'] == cust_id]

def get_loan_by_number(loan_number):
    """Get loan by number"""
    if USE_DATABASE:
        loan = Loan.query.get(loan_number)
        return loan.to_dict() if loan else None
    else:
        loan = next((l for l in mock_db.loans if l['loan_number'] == loan_number), None)
        return loan

def create_loan(data):
    """Create a new loan"""
    if USE_DATABASE:
        # Generate loan number if not provided
        loan_number = data.get('loan_number', str(random.randint(10000, 99999)))
        
        loan = Loan(
            loan_number=loan_number,
            cust_id=data['cust_id'],
            loan_type=data['loan_type'],
            amount=data['amount']
        )
        db.session.add(loan)
        db.session.commit()
        return loan.to_dict()
    else:
        new_loan = {
            'loan_number': data.get('loan_number', mock_db.get_next_loan_number()),
            'cust_id': data['cust_id'],
            'loan_type': data['loan_type'],
            'amount': data['amount']
        }
        mock_db.loans.append(new_loan)
        return new_loan

def update_loan(loan_number, data):
    """Update loan information"""
    if USE_DATABASE:
        loan = Loan.query.get(loan_number)
        if not loan:
            return None
        
        loan.loan_type = data.get('loan_type', loan.loan_type)
        loan.amount = data.get('amount', loan.amount)
        
        db.session.commit()
        return loan.to_dict()
    else:
        loan = next((l for l in mock_db.loans if l['loan_number'] == loan_number), None)
        if loan:
            loan.update({
                'loan_type': data.get('loan_type', loan['loan_type']),
                'amount': data.get('amount', loan['amount'])
            })
        return loan

def delete_loan(loan_number):
    """Delete a loan"""
    if USE_DATABASE:
        loan = Loan.query.get(loan_number)
        if not loan:
            return False
        db.session.delete(loan)
        db.session.commit()
        return True
    else:
        loan = next((l for l in mock_db.loans if l['loan_number'] == loan_number), None)
        if loan:
            mock_db.loans.remove(loan)
            return True
        return False