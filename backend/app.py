from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime

app = Flask(__name__)
CORS(app)

DB_PATH = 'todo.db'

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                time TEXT,
                task TEXT,
                completed INTEGER DEFAULT 0,
                created_at TEXT
            )
        ''')
        conn.commit()

@app.route('/tasks', methods=['GET'])
def get_tasks():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
        tasks = [
            {
                'id': row[0],
                'time': row[1],
                'task': row[2],
                'completed': bool(row[3]),
                'created_at': row[4]
            } for row in cursor.fetchall()
        ]
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    task_time = data['time']
    task_text = data['task']
    created_at = datetime.now().isoformat()
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (time, task, created_at) VALUES (?, ?, ?)",
                       (task_time, task_text, created_at))
        conn.commit()
    return jsonify({'result': 'success'}), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.json
    completed = int(data.get('completed', 0))
    task_text = data.get('task')
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        if task_text:
            cursor.execute("UPDATE tasks SET completed=?, task=? WHERE id=?",
                           (completed, task_text, task_id))
        else:
            cursor.execute("UPDATE tasks SET completed=? WHERE id=?",
                           (completed, task_id))
        conn.commit()
    return jsonify({'result': 'success'})

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        conn.commit()
    return jsonify({'result': 'success'})

@app.route('/analytics', methods=['GET'])
def analytics():
    now = datetime.now().isoformat()
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT completed, COUNT(*) FROM tasks GROUP BY completed")
        stats = {0: 0, 1: 0}
        for row in cursor.fetchall():
            stats[row[0]] = row[1]
        cursor.execute("SELECT COUNT(*) FROM tasks")
        total = cursor.fetchone()[0]
    yet_to_complete = total - stats[1] - stats[0]
    data = {
        'completed': stats.get(1, 0),
        'missed': stats.get(0, 0),
        'yet': yet_to_complete if yet_to_complete > 0 else 0
    }
    return jsonify(data)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
