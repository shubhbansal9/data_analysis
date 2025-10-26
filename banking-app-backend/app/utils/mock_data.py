"""
Mock data for testing without MySQL database
"""

class MockDatabase:
    def __init__(self):
        self.customers = [
            {'cust_id': 1, 'customer_name': 'Rahul', 'phone_number': '9875654635', 'location': 'T Nagar'},
            {'cust_id': 2, 'customer_name': 'Pavan', 'phone_number': '9672654635', 'location': 'OMR'},
            {'cust_id': 3, 'customer_name': 'Ramu', 'phone_number': '8983654635', 'location': 'Perungudi'},
            {'cust_id': 4, 'customer_name': 'Raju', 'phone_number': '9875654564', 'location': 'T Nagar'},
            {'cust_id': 5, 'customer_name': 'Ravi', 'phone_number': '6875654635', 'location': 'ECR'}
        ]
        
        self.accounts = [
            {'cust_id': 1, 'account_id': '12545665', 'account_type': 'Savings', 'balance': 50000},
            {'cust_id': 1, 'account_id': '1245698', 'account_type': 'FD', 'balance': 80000},
            {'cust_id': 1, 'account_id': '65897526', 'account_type': 'RD', 'balance': 60000},
            {'cust_id': 3, 'account_id': '6963645', 'account_type': 'Savings', 'balance': 6000},
            {'cust_id': 5, 'account_id': '6396580', 'account_type': 'Savings', 'balance': 90000}
        ]
        
        self.loans = [
            {'cust_id': 2, 'loan_number': '69587', 'loan_type': 'Car Loan', 'amount': 900000},
            {'cust_id': 3, 'loan_number': '45697', 'loan_type': 'Personal Loan', 'amount': 80000},
            {'cust_id': 1, 'loan_number': '45668', 'loan_type': 'Home Loan', 'amount': 6000000},
            {'cust_id': 2, 'loan_number': '569874', 'loan_type': 'Personal Loan', 'amount': 200000},
            {'cust_id': 5, 'loan_number': '63698', 'loan_type': 'Home Loan', 'amount': 9000000}
        ]
        
        self.cards = [
            {'cust_id': 1, 'card_number': '1245365299745', 'card_type': 'Movie Credit Card', 'max_limit': 300000},
            {'cust_id': 2, 'card_number': '6961246989369', 'card_type': 'Petrol Credit Card', 'max_limit': 200000},
            {'cust_id': 2, 'card_number': '6968712909365', 'card_type': 'Regular Card', 'max_limit': 300000},
            {'cust_id': 3, 'card_number': '6981246974562', 'card_type': 'Petrol Credit Card', 'max_limit': 300000},
            {'cust_id': 4, 'card_number': '9856246989369', 'card_type': 'Regular Card', 'max_limit': 300000}
        ]
        
        self.next_cust_id = 6
        self.next_account_id = 100000000
        self.next_loan_number = 100000
    
    def get_next_customer_id(self):
        cust_id = self.next_cust_id
        self.next_cust_id += 1
        return cust_id
    
    def get_next_account_id(self):
        account_id = str(self.next_account_id)
        self.next_account_id += 1
        return account_id
    
    def get_next_loan_number(self):
        loan_number = str(self.next_loan_number)
        self.next_loan_number += 1
        return loan_number

# Global mock database instance
mock_db = MockDatabase()


def add_sample_data():
    """Add sample data to database"""
    # Local imports to avoid circular import issues
    from app import db
    from app.models import Customer, Account, Loan, Card

    # Create customers
    customers_data = [
        Customer(customer_name="Rahul", phone_number="9875654635", location="T Nagar"),
        Customer(customer_name="Pavan", phone_number="9672654635", location="OMR"),
        Customer(customer_name="Ramu", phone_number="8983654635", location="Perungudi"),
        Customer(customer_name="Raju", phone_number="9875654564", location="T Nagar"),
        Customer(customer_name="Ravi", phone_number="6875654635", location="ECR"),
    ]

    for customer in customers_data:
        db.session.add(customer)
    db.session.commit()

    # Create accounts
    accounts_data = [
        Account(account_id="12545665", cust_id=1, account_type="Savings", balance=50000),
        Account(account_id="1245698", cust_id=1, account_type="FD", balance=80000),
        Account(account_id="65897526", cust_id=1, account_type="RD", balance=60000),
        Account(account_id="6963645", cust_id=3, account_type="Savings", balance=6000),
        Account(account_id="6396580", cust_id=5, account_type="Savings", balance=90000),
    ]

    for account in accounts_data:
        db.session.add(account)
    db.session.commit()

    # Create loans
    loans_data = [
        Loan(loan_number="69587", cust_id=2, loan_type="Car Loan", amount=900000),
        Loan(loan_number="45697", cust_id=3, loan_type="Personal Loan", amount=80000),
        Loan(loan_number="45668", cust_id=1, loan_type="Home Loan", amount=6000000),
        Loan(loan_number="569874", cust_id=2, loan_type="Personal Loan", amount=200000),
        Loan(loan_number="63698", cust_id=5, loan_type="Home Loan", amount=9000000),
    ]

    for loan in loans_data:
        db.session.add(loan)
    db.session.commit()

    # Create cards
    cards_data = [
        Card(card_number="1245365299745", cust_id=1, card_type="Movie Credit Card", max_limit=300000),
        Card(card_number="6961246989369", cust_id=2, card_type="Petrol Credit Card", max_limit=200000),
        Card(card_number="6968712909365", cust_id=2, card_type="Regular Card", max_limit=300000),
        Card(card_number="6981246974562", cust_id=3, card_type="Petrol Credit Card", max_limit=300000),
        Card(card_number="9856246989369", cust_id=4, card_type="Regular Card", max_limit=300000),
    ]

    for card in cards_data:
        db.session.add(card)
    db.session.commit()

    print("✅ Sample data added successfully!")