import sqlite3

# Connect to DB (if it doesn't exist it will be created)
conn = sqlite3.connect("MyProject.db")

# Create object "cursor" to execute SQL-queries
cursor = conn.cursor()

# Table - "Register" creation
cursor.execute("""
CREATE TABLE IF NOT EXISTS Register (
    id INTEGER PRIMARY KEY,
    Email TEXT NOT NULL,
    Password TEXT NOT NULL
)
""")

# Insert data record with both Email and Password
cursor.execute("""INSERT INTO Register (Email, Password) VALUES (?, ?)""", ("gelia", "1234"))

# Confirm and save data into DataBase
conn.commit()

# Close connection
conn.close()
