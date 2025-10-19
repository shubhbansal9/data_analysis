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
    
    # Register blueprints
    from app.routes.customer_routes import customer_bp
    from app.routes.account_routes import account_bp
    from app.routes.loan_routes import loan_bp
    from app.routes.card_routes import card_bp
    
    app.register_blueprint(customer_bp, url_prefix='/api')
    app.register_blueprint(account_bp, url_prefix='/api')
    app.register_blueprint(loan_bp, url_prefix='/api')
    app.register_blueprint(card_bp, url_prefix='/api')
    
    # Create tables if using MySQL
    with app.app_context():
        if os.getenv('USE_MYSQL', 'False').lower() == 'true':
            db.create_all()
            print("✅ Database tables created successfully!")
        else:
            print("⚠️  Running in MOCK DATA mode (MySQL disabled)")
    
    @app.route('/')
    def index():
        return {
            'message': 'Banking Application API',
            'version': '1.0.0',
            'status': 'running',
            'database': 'MySQL' if os.getenv('USE_MYSQL', 'False').lower() == 'true' else 'Mock Data'
        }
    
    @app.route('/health')
    def health():
        return {'status': 'healthy', 'database': 'connected' if os.getenv('USE_MYSQL', 'False').lower() == 'true' else 'mock'}
    
    return app