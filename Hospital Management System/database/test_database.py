from database.database import get_connection
import sqlite3


def show_table(table_name):

    print("\n" + "=" * 50)
    print(f"{table_name.upper()} TABLE DATA")
    print("=" * 50)

    conn = sqlite3.connect("database/hospital.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    try:

        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()

        print(f"Total {table_name.title()}: {len(rows)}")
        print()

        if len(rows) == 0:
            print("No Data Found.")

        for row in rows:
            print(dict(row))

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


# ==========================================
# DATABASE CONNECTION TEST
# ==========================================

print("=" * 50)
print("DATABASE CONNECTION TEST")
print("=" * 50)

connection = get_connection()

if connection:
    print("Database Connected Successfully")
    connection.close()
else:
    print("Connection Failed")

# ==========================================
# SHOW ALL TABLES
# ==========================================

tables = [
    "users",
    "patients",
    "doctors",
    "appointments",
    "bills",
    "reports",
    "settings"
]

for table in tables:
    show_table(table)