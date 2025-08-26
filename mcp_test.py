import sqlite3

def test_database():
    try:
        # Connect to the database
        conn = sqlite3.connect('tasks.db')
        cursor = conn.cursor()
        
        # Query all tasks
        cursor.execute("SELECT * FROM tasks")
        tasks = cursor.fetchall()
        
        print("Current tasks in database:")
        for task in tasks:
            print(f"Task ID: {task[0]}")
            print(f"Title: {task[1]}")
            print(f"Description: {task[2]}")
            print(f"Status: {task[3]}")
            print(f"Priority: {task[4]}")
            print(f"Assigned to: {task[5]}")
            print("-" * 50)
            
        conn.close()
        
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_database()
