"""Customer service: CRUD operations backed by either the real
database (SQLAlchemy) or an in-memory mock for local development.

This module uses the environment variable `USE_DATABASE` to switch
between modes. In database mode SQLAlchemy models are used and
committed to `db`. In mock mode operations use `mock_db` data
structures defined in `app.utils.mock_data`.
"""

from typing import Dict, List, Optional
import os

from app import db
from app.models import Customer
from app.utils.mock_data import mock_db


USE_DATABASE = os.getenv("USE_DATABASE", "False").lower() == "true"


def get_all_customers() -> List[Dict]:
    """Return a list of all customers as dictionaries."""
    if USE_DATABASE:
        customers = Customer.query.all()
        return [c.to_dict() for c in customers]

    # mock mode
    return mock_db.customers


def get_customer(cust_id: int) -> Optional[Dict]:
    """Return a single customer by id or None if not found."""
    if USE_DATABASE:
        customer = Customer.query.get(cust_id)
        return customer.to_dict() if customer else None

    return next((c for c in mock_db.customers if c.get("cust_id") == int(cust_id)), None)


def create_customer(data: Dict) -> Dict:
    """Create and return a new customer.

    `data` should contain at least `customer_name`, `phone_number` and
    `location` keys. Returns the created customer as a dict.
    """
    if USE_DATABASE:
        customer = Customer(
            customer_name=data.get("customer_name"),
            phone_number=data.get("phone_number"),
            location=data.get("location"),
        )
        db.session.add(customer)
        db.session.commit()
        return customer.to_dict()

    # mock mode
    new_customer = {
        "cust_id": mock_db.get_next_customer_id(),
        "customer_name": data.get("customer_name"),
        "phone_number": data.get("phone_number"),
        "location": data.get("location"),
    }
    mock_db.customers.append(new_customer)
    return new_customer


def update_customer(cust_id: int, data: Dict) -> Optional[Dict]:
    """Update customer with provided data. Returns updated customer or None."""
    if USE_DATABASE:
        customer = Customer.query.get(cust_id)
        if not customer:
            return None

        customer.customer_name = data.get("customer_name", customer.customer_name)
        customer.phone_number = data.get("phone_number", customer.phone_number)
        customer.location = data.get("location", customer.location)

        db.session.commit()
        return customer.to_dict()

    # mock mode
    customer = next((c for c in mock_db.customers if c.get("cust_id") == int(cust_id)), None)
    if not customer:
        return None

    customer["customer_name"] = data.get("customer_name", customer.get("customer_name"))
    customer["phone_number"] = data.get("phone_number", customer.get("phone_number"))
    customer["location"] = data.get("location", customer.get("location"))
    return customer


def delete_customer(cust_id: int) -> bool:
    """Delete customer by id. Returns True if deleted, False otherwise."""
    if USE_DATABASE:
        customer = Customer.query.get(cust_id)
        if not customer:
            return False

        db.session.delete(customer)
        db.session.commit()
        return True

    # mock mode
    customer = next((c for c in mock_db.customers if c.get("cust_id") == int(cust_id)), None)
    if not customer:
        return False

    mock_db.customers.remove(customer)
    return True