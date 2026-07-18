import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

print("Testing MySQL connection...")
print(f"Host: {os.environ.get('DB_HOST')}")
print(f"Port: {os.environ.get('DB_PORT')}")
print(f"User: {os.environ.get('DB_USER')}")
print(f"Password: {os.environ.get('DB_PASSWORD')}")
print(f"Database: {os.environ.get('DB_NAME')}")

try:
    # Try connecting without database first
    conn = mysql.connector.connect(
        host=os.environ.get('DB_HOST'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        port=int(os.environ.get('DB_PORT'))
    )
    print("✓ Connection successful!")
    conn.close()
except Exception as e:
    print(f"✗ Connection failed: {e}")
    
    # Try with default MySQL credentials
    print("\nTrying alternative connection...")
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            port=3306
        )
        print("✓ Connected with empty password on port 3306")
        conn.close()
    except Exception as e2:
        print(f"✗ Alternative connection failed: {e2}")
