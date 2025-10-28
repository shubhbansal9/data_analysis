from app import db
from app.models import Customer
from app.utils.logger import log_info, log_error, log_warning
import os

USE_DATABASE = os.getenv('USE_DATABASE', 'False').lower() == 'true'

def simple_login(phone_number, password=None):
    """
    Simple login without JWT - just validates user exists
    """
    try:
        if USE_DATABASE:
            customer = Customer.query.filter_by(phone_number=phone_number).first()
            
            if customer:
                log_info(f"User logged in: {customer.customer_name}", customer.cust_id)
                return {
                    'success': True,
                    'user': customer.to_dict(),
                    'message': 'Login successful'
                }
            else:
                log_warning(f"Failed login attempt for phone: {phone_number}")
                return {
                    'success': False,
                    'message': 'User not found'
                }
        else:
            from app.utils.mock_data import mock_db
            customer = next((c for c in mock_db.customers if c.get('phone_number') == phone_number), None)
            if customer:
                return {
                    'success': True,
                    'user': customer,
                    'message': 'Login successful'
                }
            return {
                'success': False,
                'message': 'User not found'
            }
    except Exception as e:
        log_error("Login error", e)
        return {
            'success': False,
            'message': 'Login failed'
        }

def get_user_by_id(cust_id):
    """Get user by customer ID"""
    try:
        if USE_DATABASE:
            customer = Customer.query.get(cust_id)
            return customer.to_dict() if customer else None
        else:
            from app.utils.mock_data import mock_db
            return next((c for c in mock_db.customers if c.get('cust_id') == cust_id), None)
    except Exception as e:
        log_error(f"Error fetching user {cust_id}", e)
        return None