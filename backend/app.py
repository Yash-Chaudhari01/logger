from flask import Flask, jsonify, request
from flask_cors import CORS
from config.database import get_db_connection
import os
import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Routes
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'ok',
        'timestamp': str(datetime.datetime.now())
    })

@app.route('/api/todos', methods=['GET'])
def get_todos():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM todos ORDER BY created_at DESC')
        todos = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(todos)
    except Exception as e:
        print(f"Error fetching todos: {e}")
        return jsonify({'error': 'Failed to fetch todos', 'details': str(e)}), 500

@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM todos WHERE id = %s', (todo_id,))
        todo = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if todo is None:
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify(todo)
    except Exception as e:
        return jsonify({'error': 'Failed to fetch todo'}), 500

@app.route('/api/todos', methods=['POST'])
def create_todo():
    try:
        data = request.get_json()
        title = data.get('title')
        description = data.get('description')
        
        if not title:
            return jsonify({'error': 'Title is required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO todos (title, description) VALUES (%s, %s)',
            (title, description)
        )
        conn.commit()
        todo_id = cursor.lastrowid
        cursor.close()
        
        # Fetch the created todo
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM todos WHERE id = %s', (todo_id,))
        new_todo = cursor.fetchone()
        cursor.close()
        conn.close()
        
        return jsonify(new_todo), 201
    except Exception as e:
        return jsonify({'error': 'Failed to create todo'}), 500

@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    try:
        data = request.get_json()
        title = data.get('title')
        description = data.get('description')
        completed = data.get('completed', False)
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE todos SET title = %s, description = %s, completed = %s WHERE id = %s',
            (title, description, completed, todo_id)
        )
        conn.commit()
        cursor.close()
        
        # Fetch the updated todo
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM todos WHERE id = %s', (todo_id,))
        updated_todo = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if updated_todo is None:
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify(updated_todo)
    except Exception as e:
        return jsonify({'error': 'Failed to update todo'}), 500

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM todos WHERE id = %s', (todo_id,))
        affected_rows = cursor.rowcount
        conn.commit()
        cursor.close()
        conn.close()
        
        if affected_rows == 0:
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify({'message': 'Todo deleted successfully'})
    except Exception as e:
        return jsonify({'error': 'Failed to delete todo'}), 500

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Something went wrong!'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=port, debug=True)
