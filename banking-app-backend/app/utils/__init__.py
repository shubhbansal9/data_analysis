# app/utils/__init__.py

# This file makes the utils directory a package

from .mock_data import mock_db, MockDatabase

__all__ = [
    'mock_db',
    'MockDatabase'
]