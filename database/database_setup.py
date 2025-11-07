import sqlite3

conn = sqlite3.connect("app.db")
cursor = conn.cursor()


# Table USER
cursor.execute("""
CREATE TABLE IF NOT EXISTS user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE
);               
""")


# Table SESSION
cursor.execute("""
CREATE TABLE IF NOT EXISTS session(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL,
    user_id INTEGER NOT NULL,
    name TEXT,
    FOREIGN KEY (user_id) REFERENCES user(id)
);               
""")




# Table TRICKS_AXIS
cursor.execute("""
CREATE TABLE IF NOT EXISTS tricks_axis(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    axis_name TEXT NOT NULL,
    rotation INTEGER NOT NULL
);               
""")


# Table TRICKS_GRAB
cursor.execute("""
CREATE TABLE IF NOT EXISTS tricks_grab(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    grab_name TEXT NOT NULL
);               
""")


# Table COMBINED_TRICK
cursor.execute("""
CREATE TABLE IF NOT EXISTS combined_trick(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    axis_id INTEGER NOT NULL,
    grab_id INTEGER NOT NULL,
    full_name TEXT NOT NULL,
    FOREIGN KEY (axis_id) REFERENCES tricks_axis(id),
    FOREIGN KEY (grab_id) REFERENCES tricks_grab(id)
);               
""")


# Table SESSION_TRICK
cursor.execute("""
CREATE TABLE IF NOT EXISTS session_trick(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id INTEGER NOT NULL,
    trick_id INTEGER NOT NULL,
    FOREIGN KEY (session_id) REFERENCES session(id),
    FOREIGN KEY (trick_id) REFERENCES combined_trick(id)
);               
""")

conn.commit()
conn.close()

print("Database was successfully created.")