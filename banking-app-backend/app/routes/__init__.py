# app/routes/__init__.py

# This file makes the routes directory a package
# and exposes all blueprints

from .customer_routes import customer_bp
from .account_routes import account_bp
from .loan_routes import loan_bp
from .card_routes import card_bp

__all__ = [
    'customer_bp',
    'account_bp',
    'loan_bp',
    'card_bp'
]