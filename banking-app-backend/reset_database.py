import os
import sys

# Delete database file
db_file = 'banking_app.db'
if os.path.exists(db_file):
    os.remove(db_file)
    print(f"✓ Deleted {db_file}")
else:
    print(f"ℹ  {db_file} not found")

# Clear cache
import shutil
for root, dirs, files in os.walk('.'):
    if '__pycache__' in dirs:
        pycache_path = os.path.join(root, '__pycache__')
        shutil.rmtree(pycache_path)
        print(f"✓ Removed {pycache_path}")

print("\n" + "=" * 50)
print("✅ Database reset complete!")
print("=" * 50)
print("\nNow run: python run.py")