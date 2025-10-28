import logging
from datetime import datetime
import os

# Create logs directory if it doesn't exist
if not os.path.exists('logs'):
    os.makedirs('logs')

# Configure logger
def setup_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Create file handler
    log_file = f'logs/banking_app_{datetime.now().strftime("%Y%m%d")}.log'
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)
    
    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
    
    return logger

# Create logger instance
app_logger = setup_logger('banking_app')

# Helper functions
def log_info(message, user_id=None):
    if user_id:
        app_logger.info(f"[User: {user_id}] {message}")
    else:
        app_logger.info(message)

def log_error(message, error=None, user_id=None):
    error_msg = f"{message} - Error: {str(error)}" if error else message
    if user_id:
        app_logger.error(f"[User: {user_id}] {error_msg}")
    else:
        app_logger.error(error_msg)

def log_warning(message, user_id=None):
    if user_id:
        app_logger.warning(f"[User: {user_id}] {message}")
    else:
        app_logger.warning(message)