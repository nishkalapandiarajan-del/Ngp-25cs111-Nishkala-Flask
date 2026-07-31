import sqlite3

# Connect to database (creates it if it doesn't exist)
conn = sqlite3.connect("student.db")

# Create a cursor
cur = conn.cursor()

# Create a table
cur.execute("""
CREATE TABLE IF NOT EXISTS student (
    id INTEGER,
    name TEXT
)
""")

print("Table created successfully!")

conn.commit()
conn.close()
