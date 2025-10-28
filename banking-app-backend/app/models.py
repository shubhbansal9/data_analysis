from app import db
from datetime import datetime

class Customer(db.Model):
    __tablename__ = 'customers'
    
    cust_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    customer_name = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(15), nullable=False, unique=True)
    location = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    password = db.Column(db.String(100))  # In production, hash this!
    role = db.Column(db.String(20), default='user')  # 'user' or 'manager'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    accounts = db.relationship('Account', backref='customer', lazy=True, cascade='all, delete-orphan')
    loans = db.relationship('Loan', backref='customer', lazy=True, cascade='all, delete-orphan')
    cards = db.relationship('Card', backref='customer', lazy=True, cascade='all, delete-orphan')
    transactions = db.relationship('Transaction', backref='customer', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'cust_id': self.cust_id,
            'customer_name': self.customer_name,
            'phone_number': self.phone_number,
            'location': self.location,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Account(db.Model):
    __tablename__ = 'accounts'
    
    account_id = db.Column(db.String(50), primary_key=True)
    cust_id = db.Column(db.Integer, db.ForeignKey('customers.cust_id'), nullable=False)
    account_type = db.Column(db.String(20), nullable=False)
    balance = db.Column(db.Float, nullable=False, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'account_id': self.account_id,
            'cust_id': self.cust_id,
            'account_type': self.account_type,
            'balance': self.balance,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Loan(db.Model):
    __tablename__ = 'loans'
    
    loan_number = db.Column(db.String(50), primary_key=True)
    cust_id = db.Column(db.Integer, db.ForeignKey('customers.cust_id'), nullable=False)
    loan_type = db.Column(db.String(50), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='Active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'loan_number': self.loan_number,
            'cust_id': self.cust_id,
            'loan_type': self.loan_type,
            'amount': self.amount,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Card(db.Model):
    __tablename__ = 'cards'
    
    card_number = db.Column(db.String(20), primary_key=True)
    cust_id = db.Column(db.Integer, db.ForeignKey('customers.cust_id'), nullable=False)
    card_type = db.Column(db.String(50), nullable=False)
    max_limit = db.Column(db.Float, nullable=False)
    used_limit = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'card_number': self.card_number,
            'cust_id': self.cust_id,
            'card_type': self.card_type,
            'max_limit': self.max_limit,
            'used_limit': self.used_limit,
            'available_limit': self.max_limit - self.used_limit,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Transaction(db.Model):
    __tablename__ = 'transactions'
    
    transaction_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    cust_id = db.Column(db.Integer, db.ForeignKey('customers.cust_id'), nullable=False)
    account_id = db.Column(db.String(50), db.ForeignKey('accounts.account_id'))
    transaction_type = db.Column(db.String(20), nullable=False)  # Deposit, Withdrawal, Transfer
    amount = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200))
    transaction_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'transaction_id': self.transaction_id,
            'cust_id': self.cust_id,
            'account_id': self.account_id,
            'transaction_type': self.transaction_type,
            'amount': self.amount,
            'description': self.description,
            'transaction_date': self.transaction_date.isoformat() if self.transaction_date else None
        }