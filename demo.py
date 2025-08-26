# setup_database.py
import sqlite3
from datetime import datetime, timedelta

def create_sample_database():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    
    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'pending',
            priority TEXT DEFAULT 'medium',
            assigned_to TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            due_date DATE
        )
    ''')
    
    # Insert sample data
    sample_tasks = [
        ("Fix login bug", "Users can't log in with special characters in password", "in_progress", "high", "alice", datetime.now() + timedelta(days=1)),
        ("Add user search", "Implement search functionality in user management", "pending", "medium", "bob", datetime.now() + timedelta(days=5)),
        ("Update documentation", "Refresh API documentation for v2.0", "pending", "low", "charlie", datetime.now() + timedelta(days=10)),
        ("Optimize database queries", "Improve performance of user lookup queries", "completed", "high", "alice", datetime.now() - timedelta(days=2)),
        ("Setup CI/CD pipeline", "Configure automated testing and deployment", "in_progress", "high", "bob", datetime.now() + timedelta(days=3))
    ]
    
    cursor.executemany(
        "INSERT INTO tasks (title, description, status, priority, assigned_to, due_date) VALUES (?, ?, ?, ?, ?, ?)",
        sample_tasks
    )
    
    conn.commit()
    conn.close()
    print("Sample database created: tasks.db")

if __name__ == "__main__":
    create_sample_database()