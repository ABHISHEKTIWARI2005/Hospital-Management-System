import sqlite3

# Database Connection
conn = sqlite3.connect("database/hospital.db")
cursor = conn.cursor()

# ===========================
# USERS TABLE
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    mobile TEXT,
    password TEXT NOT NULL,
    role TEXT NOT NULL,
    status TEXT DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ===========================
# PATIENTS TABLE
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    blood_group TEXT,
    disease TEXT,
    doctor_id INTEGER,
    mobile TEXT,
    email TEXT,
    address TEXT,
    admission_date TEXT,
    status TEXT DEFAULT 'Admitted'
)
""")

# ===========================
# DOCTORS TABLE
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    qualification TEXT,
    specialization TEXT,
    department TEXT,
    experience INTEGER,
    mobile TEXT,
    email TEXT,
    consultation_fee REAL,
    availability TEXT,
    status TEXT DEFAULT 'Available'
)
""")

# ===========================
# APPOINTMENTS TABLE
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date TEXT,
    appointment_time TEXT,
    reason TEXT,
    status TEXT DEFAULT 'Scheduled',
    remarks TEXT
)
""")

# ===========================
# BILLS TABLE
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS bills (
    bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    appointment_id INTEGER,
    consultation_fee REAL,
    medicine_fee REAL,
    lab_fee REAL,
    room_charge REAL,
    other_charge REAL,
    discount REAL,
    gst REAL,
    total_amount REAL,
    payment_mode TEXT,
    payment_status TEXT,
    bill_date TEXT
)
""")

# ===========================
# REPORTS TABLE
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS reports (
    report_id INTEGER PRIMARY KEY AUTOINCREMENT,
    report_name TEXT,
    generated_by TEXT,
    generated_date TEXT
)
""")

# ===========================
# SETTINGS TABLE
# ===========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hospital_name TEXT,
    hospital_address TEXT,
    phone TEXT,
    email TEXT,
    theme TEXT,
    logo TEXT
)
""")

conn.commit()
conn.close()

print("=" * 50)
print("Hospital Database Created Successfully!")
print("All Tables Created Successfully!")
print("=" * 50)