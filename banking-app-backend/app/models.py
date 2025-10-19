from app import db
from datetime import datetime

class Customer(db.Model):
    __tablename__ = 'customers'
    
    cust_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    customer_name = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(15), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    accounts = db.relationship('Account', backref='customer', lazy=True, cascade='all, delete-orphan')
    loans = db.relationship('Loan', backref='customer', lazy=True, cascade='all, delete-orphan')
    cards = db.relationship('Card', backref='customer', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'cust_id': self.cust_id,
            'customer_name': self.customer_name,
            'phone_number': self.phone_number,
            'location': self.location,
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
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'loan_number': self.loan_number,
            'cust_id': self.cust_id,
            'loan_type': self.loan_type,
            'amount': self.amount,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Card(db.Model):
    __tablename__ = 'cards'
    
    card_number = db.Column(db.String(20), primary_key=True)
    cust_id = db.Column(db.Integer, db.ForeignKey('customers.cust_id'), nullable=False)
    card_type = db.Column(db.String(50), nullable=False)
    max_limit = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'card_number': self.card_number,
            'cust_id': self.cust_id,
            'card_type': self.card_type,
            'max_limit': self.max_limit,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }