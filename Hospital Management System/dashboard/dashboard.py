import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime

from patients.patients import PatientsPage
from doctors.doctors import DoctorsPage
from appointments.appointments import AppointmentsPage
from billing.billing import BillingPage
from reports.reports import ReportsPage

from database import fetch_one, fetch_all
from settings.settings import SettingsPage


class Dashboard:

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.root.title("Hospital Management System")
        self.root.geometry("1400x800")
        self.root.state("zoomed")
        self.root.configure(bg="#ecf0f1")

        # ==========================
        # TREEVIEW STYLE
        # ==========================

        style = ttk.Style()

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 11)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 11, "bold")
        )

        # ==========================
        # HEADER
        # ==========================

        self.header = tk.Frame(
            self.root,
            bg="#003366",
            height=75
        )

        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        tk.Label(
            self.header,
            text="Hospital Management System",
            bg="#003366",
            fg="white",
            font=("Arial", 24, "bold")
        ).pack(side="left", padx=25)

        self.time_label = tk.Label(
            self.header,
            bg="#003366",
            fg="white",
            font=("Arial", 12, "bold")
        )

        self.time_label.pack(side="right", padx=20)

        self.user_label = tk.Label(
            self.header,
            text=f"Welcome : {self.user['full_name']}",
            bg="#003366",
            fg="white",
            font=("Arial", 12, "bold")
        )

        self.user_label.pack(side="right", padx=20)

        # ==========================
        # BODY
        # ==========================

        self.body = tk.Frame(
            self.root,
            bg="#ecf0f1"
        )

        self.body.pack(fill="both", expand=True)

        # ==========================
        # LEFT MENU
        # ==========================

        self.menu = tk.Frame(
            self.body,
            bg="#2c3e50",
            width=220
        )

        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        buttons = [

            ("Dashboard", self.open_dashboard),
            ("Patients", self.open_patients),
            ("Doctors", self.open_doctors),
            ("Appointments", self.open_appointments),
            ("Billing", self.open_billing),
            ("Reports", self.open_reports),
            ("Settings", self.open_settings),
            ("Logout", self.logout)

        ]

        for text, command in buttons:

            tk.Button(

                self.menu,

                text=text,

                command=command,

                bg="#34495e",

                fg="white",

                activebackground="#2980b9",

                activeforeground="white",

                relief="flat",

                cursor="hand2",

                font=("Arial", 12, "bold"),

                width=18,

                pady=10

            ).pack(pady=6)

        # ==========================
        # CONTENT
        # ==========================

        self.content = tk.Frame(
            self.body,
            bg="#ecf0f1"
        )

        self.content.pack(side="left", fill="both", expand=True)

        self.open_dashboard()
        self.update_clock()

    # ===================================
    # CLOCK
    # ===================================

    def update_clock(self):

        try:

            current = datetime.now().strftime("%d %B %Y   %I:%M:%S %p")

            self.time_label.config(text=current)

            self.root.after(1000, self.update_clock)

        except tk.TclError:
            pass

    # ===================================
    # CLEAR
    # ===================================

    def clear_content(self):

        for widget in self.content.winfo_children():

            widget.destroy()

    # ===================================
    # DASHBOARD
    # ===================================

    def open_dashboard(self):

        self.clear_content()

        tk.Label(

            self.content,

            text="Dashboard",

            bg="#ecf0f1",

            fg="#003366",

            font=("Arial", 28, "bold")

        ).pack(pady=(20,5))

        tk.Label(

            self.content,

            text="Hospital Management System Successfully Logged In",

            bg="#ecf0f1",

            font=("Arial", 15)

        ).pack()

        # ==========================
        # STATISTICS
        # ==========================

        patient_count = fetch_one(
            "SELECT COUNT(*) AS total FROM patients"
        )["total"]

        doctor_count = fetch_one(
            "SELECT COUNT(*) AS total FROM doctors"
        )["total"]

        appointment_count = fetch_one(
            "SELECT COUNT(*) AS total FROM appointments"
        )["total"]

        bill_count = fetch_one(
            "SELECT COUNT(*) AS total FROM bills"
        )["total"]

        stats = [

            ("Patients", patient_count, "#3498db"),

            ("Doctors", doctor_count, "#2ecc71"),

            ("Appointments", appointment_count, "#f39c12"),

            ("Bills", bill_count, "#e74c3c")

        ]

        card_frame = tk.Frame(
            self.content,
            bg="#ecf0f1"
        )

        card_frame.pack(pady=30)

        for i, (title, value, color) in enumerate(stats):

            card = tk.Frame(
                card_frame,
                bg=color,
                width=280,
                height=150,
                bd=2,
                relief="raised"
            )

            card.grid(
                row=0,
                column=i,
                padx=15
            )

            card.pack_propagate(False)

            tk.Label(
                card,
                text=title,
                bg=color,
                fg="white",
                font=("Arial", 18, "bold")
            ).pack(pady=(20,10))

            tk.Label(
                card,
                text=str(value),
                bg=color,
                fg="white",
                font=("Arial", 38, "bold")
            ).pack()

        # ===================================
        # RECENT PATIENTS
        # ===================================

        tk.Label(
            self.content,
            text="Recent Patients",
            font=("Arial", 18, "bold"),
            fg="#003366",
            bg="#ecf0f1"
        ).pack(pady=(20, 5))

        patient_table = ttk.Treeview(
            self.content,
            columns=("ID", "Name", "Disease"),
            show="headings",
            height=5
        )

        patient_table.heading("ID", text="Patient ID")
        patient_table.heading("Name", text="Patient Name")
        patient_table.heading("Disease", text="Disease")

        patient_table.pack(fill="x", padx=20, pady=10)

        patient_table.column("ID", width=120, anchor="center")
        patient_table.column("Name", anchor="w", width=300)
        patient_table.column("Disease", anchor="w", width=300)

        

        try:

            patients = fetch_all("""

                SELECT patient_id, name, disease

                FROM patients

                ORDER BY patient_id DESC

                LIMIT 5

            """)

            for row in patients:

                patient_table.insert(
                    "",
                    "end",
                    values=(
                        row["patient_id"],
                        row["name"],
                        row["disease"]
                    )
                )

        except Exception as e:

            print("Patient Error :", e)

        # ===================================
        # RECENT APPOINTMENTS
        # ===================================

        tk.Label(
            self.content,
            text="Recent Appointments",
            font=("Arial", 18, "bold"),
            fg="#003366",
            bg="#ecf0f1"
        ).pack(pady=(25, 5))

        appointment_table = ttk.Treeview(
            self.content,
            columns=("ID", "Patient", "Doctor", "Date", "Time"),
            show="headings",
            height=5
        )

        appointment_table.heading("ID", text="Appointment ID")
        appointment_table.heading("Patient", text="Patient")
        appointment_table.heading("Doctor", text="Doctor")
        appointment_table.heading("Date", text="Date")
        appointment_table.heading("Time", text="Time")

        appointment_table.pack(fill="x", padx=20, pady=10)

        appointment_table.column("ID", width=120, anchor="center")
        appointment_table.column("Patient", width=250, anchor="w")
        appointment_table.column("Doctor", width=250, anchor="w")
        appointment_table.column("Date", width=180, anchor="center")
        appointment_table.column("Time", width=150, anchor="center")

        

        try:

            appointments = fetch_all("""

                SELECT

                    a.appointment_id,

                    p.name AS patient_name,

                    d.name AS doctor_name,

                    a.appointment_date,

                    a.appointment_time

                FROM appointments a

                LEFT JOIN patients p

                ON a.patient_id = p.patient_id

                LEFT JOIN doctors d

                ON a.doctor_id = d.doctor_id

                ORDER BY a.appointment_id DESC

                LIMIT 5

            """)

            for row in appointments:

                appointment_table.insert(
                    "",
                    "end",
                    values=(
                        row["appointment_id"],
                        row["patient_name"],
                        row["doctor_name"],
                        row["appointment_date"],
                        row["appointment_time"]
                    )
                )

        except Exception as e:

            print("Appointment Error :", e)

    # ===================================
    # MENU FUNCTIONS
    # ===================================

    def open_patients(self):

        self.clear_content()
        PatientsPage(self.content)

    def open_doctors(self):

        self.clear_content()
        DoctorsPage(self.content)

    def open_appointments(self):

        self.clear_content()
        AppointmentsPage(self.content)

    def open_billing(self):

        self.clear_content()
        BillingPage(self.content)

    def open_reports(self):

        self.clear_content()
        ReportsPage(self.content)

    # ===================================
    # SETTINGS
    # ===================================

    def open_settings(self):

        self.clear_content()

        SettingsPage(

            self.content,

            self.user,

            self.logout

        )

    # ===================================
    # LOGOUT
    # ===================================

    def logout(self):

        if messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        ):

            for widget in self.root.winfo_children():
                widget.destroy()

            from authentication.login import LoginWindow

            LoginWindow(self.root)