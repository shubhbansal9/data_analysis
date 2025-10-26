import os

class Config:
    # Secret key
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    
    # Database configuration
    USE_DATABASE = os.getenv('USE_DATABASE', 'False').lower() == 'true'
    DB_TYPE = os.getenv('DB_TYPE', 'sqlite')
    
    # Print for debugging
    print(f"[CONFIG] USE_DATABASE = {USE_DATABASE}")
    print(f"[CONFIG] DB_TYPE = {DB_TYPE}")
    
    if USE_DATABASE:
        if DB_TYPE == 'sqlite':
            # Get absolute path for database
            import os
            basedir = os.path.abspath(os.path.dirname(__file__))
            db_path = os.path.join(os.path.dirname(basedir), 'banking_app.db')
            SQLALCHEMY_DATABASE_URI = f'sqlite:///{db_path}'
            print(f"[CONFIG] Database will be created at: {db_path}")
        else:
            SQLALCHEMY_DATABASE_URI = 'sqlite:///banking_app.db'
    else:
        SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True