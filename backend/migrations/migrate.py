import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def migrate():
    try:
        # Connect to MySQL without specifying database
        conn = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'root'),
            password=os.environ.get('DB_PASSWORD', ''),
            port=int(os.environ.get('DB_PORT', 3306))
        )
        cursor = conn.cursor()
        
        # Create database
        db_name = os.environ.get('DB_NAME', 'todo_db')
        cursor.execute(f'CREATE DATABASE IF NOT EXISTS {db_name}')
        print(f'Database {db_name} created or already exists')
        
        # Use the database
        cursor.execute(f'USE {db_name}')
        
        # Create todos table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS todos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                completed BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
        ''')
        print('Todos table created or already exists')
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print('Migration completed successfully')
        
    except Exception as e:
        print(f'Migration failed: {e}')
        exit(1)

if __name__ == '__main__':
    migrate()
