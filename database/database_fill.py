import sqlite3

conn = sqlite3.connect("database/app.db")
cursor = conn.cursor()


conn.commit()
conn.close()
