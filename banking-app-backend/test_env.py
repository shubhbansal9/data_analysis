from dotenv import load_dotenv
import os

load_dotenv()

print("=" * 60)
print("ENVIRONMENT VARIABLES CHECK")
print("=" * 60)
print(f"USE_DATABASE: {os.getenv('USE_DATABASE')}")
print(f"DB_TYPE: {os.getenv('DB_TYPE')}")
print(f"Current Directory: {os.getcwd()}")
print("=" * 60)

# Check if database file exists
import os.path
db_file = 'banking_app.db'
if os.path.exists(db_file):
    print(f"✓ Database file EXISTS: {os.path.abspath(db_file)}")
else:
    print(f"✗ Database file NOT FOUND: {os.path.abspath(db_file)}")