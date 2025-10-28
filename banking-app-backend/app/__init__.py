from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize SQLAlchemy
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object('app.config.Config')
    
    # Enable CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Initialize database
    db.init_app(app)
    
    # Import models here to avoid circular import
    from app.models import Customer, Account, Loan, Card, Transaction
    
    # Register blueprints - IMPORT INSIDE FUNCTION
    with app.app_context():
        from app.routes.customer_routes import customer_bp
        from app.routes.account_routes import account_bp
        from app.routes.loan_routes import loan_bp
        from app.routes.card_routes import card_bp
        from app.routes.auth_routes import auth_bp
        from app.routes.transaction_routes import transaction_bp
        
        app.register_blueprint(customer_bp, url_prefix='/api')
        app.register_blueprint(account_bp, url_prefix='/api')
        app.register_blueprint(loan_bp, url_prefix='/api')
        app.register_blueprint(card_bp, url_prefix='/api')
        app.register_blueprint(auth_bp, url_prefix='/api')
        app.register_blueprint(transaction_bp, url_prefix='/api')
        
        # Create tables and add data
        use_db = os.getenv('USE_DATABASE', 'False').lower() == 'true'
        
        if use_db:
            print("[APP] Creating database tables...")
            try:
                # Drop and recreate tables
                db.drop_all()
                db.create_all()
                print("✅ Database tables created successfully!")
                
                # Add sample data
                add_sample_data()
                
                print(f"✅ Database ready! Using: {os.getenv('DB_TYPE', 'sqlite').upper()}")
                
            except Exception as e:
                print(f"❌ Error creating database: {e}")
                import traceback
                traceback.print_exc()
        else:
            print("⚠️  Running in MOCK DATA mode (Database disabled)")
    
    @app.route('/')
    def index():
        return {
            'message': 'Banking Application API',
            'version': '1.0.0',
            'status': 'running',
            'database': 'SQLite' if os.getenv('USE_DATABASE', 'False').lower() == 'true' else 'Mock Data'
        }
    
    @app.route('/health')
    def health():
        db_status = 'connected' if os.getenv('USE_DATABASE', 'False').lower() == 'true' else 'mock'
        return {'status': 'healthy', 'database': db_status}
    
    return app


def add_sample_data():
    """Add sample data to database"""
    from app.models import Customer, Account, Loan, Card, Transaction
    from app.utils.logger import log_info, log_error
    from datetime import datetime, timedelta
    
    try:
        # Create customers with roles
        print("📊 Adding sample data to database...")
        
        customers_data = [
            Customer(customer_name='Rahul', phone_number='9875654635', location='T Nagar', email='rahul@email.com', role='user'),
            Customer(customer_name='Pavan', phone_number='9672654635', location='OMR', email='pavan@email.com', role='user'),
            Customer(customer_name='Ramu', phone_number='8983654635', location='Perungudi', email='ramu@email.com', role='user'),
            Customer(customer_name='Manager', phone_number='1111111111', location='Head Office', email='manager@bank.com', role='manager'),
            Customer(customer_name='Ravi', phone_number='6875654635', location='ECR', email='ravi@email.com', role='user')
        ]
        
        for customer in customers_data:
            db.session.add(customer)
        db.session.commit()
        print("  ✓ Added 5 customers (1 manager, 4 users)")
        
        # Create accounts
        accounts_data = [
            Account(account_id='12545665', cust_id=1, account_type='Savings', balance=50000),
            Account(account_id='1245698', cust_id=1, account_type='FD', balance=80000),
            Account(account_id='65897526', cust_id=1, account_type='RD', balance=60000),
            Account(account_id='6963645', cust_id=3, account_type='Savings', balance=6000),
            Account(account_id='6396580', cust_id=5, account_type='Savings', balance=90000)
        ]
        
        for account in accounts_data:
            db.session.add(account)
        db.session.commit()
        print("  ✓ Added 5 accounts")
        
        # Create loans
        loans_data = [
            Loan(loan_number='69587', cust_id=2, loan_type='Car Loan', amount=900000, status='Active'),
            Loan(loan_number='45697', cust_id=3, loan_type='Personal Loan', amount=80000, status='Active'),
            Loan(loan_number='45668', cust_id=1, loan_type='Home Loan', amount=6000000, status='Active'),
            Loan(loan_number='569874', cust_id=2, loan_type='Personal Loan', amount=200000, status='Active'),
            Loan(loan_number='63698', cust_id=5, loan_type='Home Loan', amount=9000000, status='Active')
        ]
        
        for loan in loans_data:
            db.session.add(loan)
        db.session.commit()
        print("  ✓ Added 5 loans")
        
        # Create cards
        cards_data = [
            Card(card_number='1245365299745', cust_id=1, card_type='Movie Credit Card', max_limit=300000, used_limit=50000),
            Card(card_number='6961246989369', cust_id=2, card_type='Petrol Credit Card', max_limit=200000, used_limit=30000),
            Card(card_number='6968712909365', cust_id=2, card_type='Regular Card', max_limit=300000, used_limit=100000),
            Card(card_number='6981246974562', cust_id=3, card_type='Petrol Credit Card', max_limit=300000, used_limit=75000),
            Card(card_number='9856246989369', cust_id=1, card_type='Regular Card', max_limit=300000, used_limit=150000)
        ]
        
        for card in cards_data:
            db.session.add(card)
        db.session.commit()
        print("  ✓ Added 5 cards")
        
        # Create sample transactions
        transactions_data = [
            Transaction(cust_id=1, account_id='12545665', transaction_type='Deposit', amount=10000, description='Salary Credit', transaction_date=datetime.utcnow() - timedelta(days=5)),
            Transaction(cust_id=1, account_id='12545665', transaction_type='Withdrawal', amount=2000, description='ATM Withdrawal', transaction_date=datetime.utcnow() - timedelta(days=3)),
            Transaction(cust_id=1, account_id='12545665', transaction_type='Deposit', amount=5000, description='Freelance Payment', transaction_date=datetime.utcnow() - timedelta(days=1)),
            Transaction(cust_id=3, account_id='6963645', transaction_type='Deposit', amount=3000, description='Cash Deposit', transaction_date=datetime.utcnow() - timedelta(days=4)),
            Transaction(cust_id=3, account_id='6963645', transaction_type='Withdrawal', amount=1500, description='Online Purchase', transaction_date=datetime.utcnow() - timedelta(days=2)),
        ]
        
        for transaction in transactions_data:
            db.session.add(transaction)
        db.session.commit()
        print("  ✓ Added sample transactions")
        
        log_info("Sample data added successfully to database")
        print("✅ Sample data added successfully!")
        
    except Exception as e:
        log_error("Error adding sample data", e)
        print(f"❌ Error adding sample data: {e}")
        db.session.rollback()