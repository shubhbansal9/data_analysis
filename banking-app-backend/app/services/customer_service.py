from app import db
from app.models import Customer
from app.utils.mock_data import mock_db
import os

USE_MYSQL = os.getenv('USE_MYSQL', 'False').lower() == 'true'

def get_all_customers():
    """Get all customers"""
    if USE_MYSQL:
        customers = Customer.query.all()
        return [customer.to_dict() for customer in customers]
    else:
        return mock_db.customers

def get_customer_by_id(cust_id):
    """Get customer by ID"""
    if USE_MYSQL:
        customer = Customer.query.get(cust_id)
        return customer.to_dict() if customer else None
    else:
        customer = next((c for c in mock_db.customers if c['cust_id'] == cust_id), None)
        return customer

def create_customer(data):
    """Create a new customer"""
    if USE_MYSQL:
        customer = Customer(
            customer_name=data['customer_name'],
            phone_number=data['phone_number'],
            location=data['location']
        )
        db.session.add(customer)
        db.session.commit()
        return customer.to_dict()
    else:
        new_customer = {
            'cust_id': mock_db.get_next_customer_id(),
            'customer_name': data['customer_name'],
            'phone_number': data['phone_number'],
            'location': data['location']
        }
        mock_db.customers.append(new_customer)
        return new_customer

def update_customer(cust_id, data):
    """Update customer information"""
    if USE_MYSQL:
        customer = Customer.query.get(cust_id)
        if not customer:
            return None
        
        customer.customer_name = data.get('customer_name', customer.customer_name)
        customer.phone_number = data.get('phone_number', customer.phone_number)
        customer.location = data.get('location', customer.location)
        
        db.session.commit()
        return customer.to_dict()
    else:
        customer = next((c for c in mock_db.customers if c['cust_id'] == cust_id), None)
        if customer:
            customer.update({
                'customer_name': data.get('customer_name', customer['customer_name']),
                'phone_number': data.get('phone_number', customer['phone_number']),
                'location': data.get('location', customer['location'])
            })
        return customer

def delete_customer(cust_id):
    """Delete a customer"""
    if USE_MYSQL:
        customer = Customer.query.get(cust_id)
        if not customer:
            return False
        db.session.delete(customer)
        db.session.commit()
        return True
    else:
        customer = next((c for c in mock_db.customers if c['cust_id'] == cust_id), None)
        if customer:
            mock_db.customers.remove(customer)
            return True
        return False