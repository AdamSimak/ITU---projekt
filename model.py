import sqlite3
import os

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "database/app.db"))


# TRICK VALUES
def get_axis_values():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT axis_name FROM tricks_axis;")
    values = [row[0] for row in cursor.fetchall()]
    conn.close()
    return values

def get_rotation_values():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT rotation FROM tricks_axis;")
    values = [str(row[0]) for row in cursor.fetchall()]
    conn.close()
    return values

def get_grab_values():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT grab_name FROM tricks_grab;")
    values = [row[0] for row in cursor.fetchall()]
    conn.close()
    return values



# SESSIONS

def get_user_id (username):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM user WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user[0] if user else None


def get_sessions_for_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.id, s.name, s.date, COUNT(st.trick_id) as tricks_count
        FROM session s
        LEFT JOIN session_trick st ON s.id = st.session_id
        WHERE s.user_id = ?
        GROUP BY s.id
        ORDER BY s.date DESC;              
    """, (user_id,))
    sessions = cursor.fetchall()
    conn.close()
    return sessions

