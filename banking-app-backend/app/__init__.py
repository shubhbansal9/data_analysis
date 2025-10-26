from dotenv import load_dotenv
import os
import traceback
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

# Load environment variables FIRST
load_dotenv()


print("=" * 60)
print("LOADING APPLICATION")
print("=" * 60)
print(f"USE_DATABASE from env: {os.getenv('USE_DATABASE')}")
print(f"DB_TYPE from env: {os.getenv('DB_TYPE')}")
print("=" * 60)

# Initialize SQLAlchemy
db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    # Load configuration
    app.config.from_object("app.config.Config")

    # Log configured DB URI if present
    try:
        print(f"[APP] Database URI: {app.config.get('SQLALCHEMY_DATABASE_URI')}")
    except Exception:
        pass

    # Enable CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Initialize database
    db.init_app(app)

    # Register blueprints
    from app.routes.customer_routes import customer_bp
    from app.routes.account_routes import account_bp
    from app.routes.loan_routes import loan_bp
    from app.routes.card_routes import card_bp

    app.register_blueprint(customer_bp, url_prefix="/api")
    app.register_blueprint(account_bp, url_prefix="/api")
    app.register_blueprint(loan_bp, url_prefix="/api")
    app.register_blueprint(card_bp, url_prefix="/api")

    # Create tables and add data
    with app.app_context():
        use_db = os.getenv("USE_DATABASE", "False").lower() == "true"
        print(f"[APP] USE_DATABASE evaluated to: {use_db}")

        if use_db:
            print("[APP] Creating database tables...")
            try:
                # Import models here to avoid circular imports
                from app.models import Customer

                db.create_all()
                print("✅ Database tables created successfully!")

                # Check if data exists
                customer_count = Customer.query.count()
                print(f"[APP] Current customer count: {customer_count}")

                if customer_count == 0:
                    print("[APP] Adding sample data...")
                    add_sample_data()
                else:
                    print(f"ℹ️  Database already has {customer_count} customers")

                print(f"✅ Database ready! Using: {os.getenv('DB_TYPE', 'sqlite').upper()}")

                # If using SQLite, print db file info
                uri = app.config.get("SQLALCHEMY_DATABASE_URI", "")
                if uri.startswith("sqlite:///"):
                    db_path = uri.replace("sqlite:///", "")
                    if os.path.exists(db_path):
                        print(f"✅ Database file created at: {os.path.abspath(db_path)}")
                        print(f"   File size: {os.path.getsize(db_path)} bytes")

            except Exception as exc:
                print(f"❌ Error creating database: {exc}")
                traceback.print_exc()
        else:
            print("⚠️  Running in MOCK DATA mode (Database disabled)")

    @app.route("/")
    def index():
        return {
            "message": "Banking Application API",
            "version": "1.0.0",
            "status": "running",
            "database": "SQLite" if os.getenv("USE_DATABASE", "False").lower() == "true" else "Mock Data",
        }

    @app.route("/health")
    def health():
        db_status = "connected" if os.getenv("USE_DATABASE", "False").lower() == "true" else "mock"
        return {"status": "healthy", "database": db_status}

    @app.route("/reset-database", methods=["POST"])
    def reset_database():
        """Reset database with fresh sample data"""
        use_db = os.getenv("USE_DATABASE", "False").lower() == "true"
        if not use_db:
            return {"message": "Database mode is not enabled"}, 400

        try:
            # Import models locally to avoid circular imports
            from app.models import Customer, Account, Loan, Card

            # Clear all data (use session.query.delete for best compatibility)
            db.session.query(Card).delete()
            db.session.query(Loan).delete()
            db.session.query(Account).delete()
            db.session.query(Customer).delete()
            db.session.commit()

            # Add fresh data
            add_sample_data()

            return {
                "message": "Database reset successfully!",
                "customers": Customer.query.count(),
                "accounts": Account.query.count(),
                "loans": Loan.query.count(),
                "cards": Card.query.count(),
            }, 200
        except Exception as exc:
            traceback.print_exc()
            return {"error": str(exc)}, 500

    return app


def add_sample_data():
    """Add sample data to database"""
    from app.models import Customer, Account, Loan, Card

    try:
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
        print("  ✓ Added 5 customers")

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
        print("  ✓ Added 5 accounts")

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
        print("  ✓ Added 5 loans")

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
        print("  ✓ Added 5 cards")

        print("✅ Sample data added successfully!")

    except Exception as exc:
        print(f"❌ Error adding sample data: {exc}")
        db.session.rollback()
        traceback.print_exc()