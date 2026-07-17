import sqlite3

conn = sqlite3.connect("database/hospital.db")
cursor = conn.cursor()

try:
    cursor.execute("""
    ALTER TABLE appointments
    ADD COLUMN reason TEXT
    """)
    conn.commit()
    print("SUCCESS: 'reason' column added.")
except Exception as e:
    print("ERROR:", e)

conn.close()