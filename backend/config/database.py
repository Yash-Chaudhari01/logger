import mysql.connector
from mysql.connector import pooling
import os
from dotenv import load_dotenv

load_dotenv()

connection_pool = None

def get_connection_pool():
    """Create or return the connection pool"""
    global connection_pool
    if connection_pool is None:
        try:
            connection_pool = pooling.MySQLConnectionPool(
                pool_name="todo_pool",
                pool_size=5,
                host=os.environ.get('DB_HOST', 'localhost'),
                user=os.environ.get('DB_USER', 'root'),
                password=os.environ.get('DB_PASSWORD', ''),
                database=os.environ.get('DB_NAME', 'todo_db'),
                port=int(os.environ.get('DB_PORT', 3306))
            )
        except Exception as e:
            print(f"Warning: Could not create connection pool: {e}")
            print("Using direct connections instead")
    return connection_pool

def get_db_connection():
    """Get a connection from the pool or create a direct connection"""
    pool = get_connection_pool()
    if pool:
        return pool.get_connection()
    else:
        # Fallback to direct connection
        return mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'root'),
            password=os.environ.get('DB_PASSWORD', ''),
            database=os.environ.get('DB_NAME', 'todo_db'),
            port=int(os.environ.get('DB_PORT', 3306))
        )
