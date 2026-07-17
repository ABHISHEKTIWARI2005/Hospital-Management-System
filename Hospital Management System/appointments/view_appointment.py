import tkinter as tk
from tkinter import ttk

from database import fetch_all


class ViewAppointmentPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="View Appointments",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        columns = (
            "ID",
            "Patient",
            "Doctor",
            "Date",
            "Time",
            "Reason",
            "Status"
        )

        self.tree = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings",
            height=18
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.load_data()

    def load_data(self):

        query = """
        SELECT
            a.appointment_id,
            p.name AS patient_name,
            d.name AS doctor_name,
            a.appointment_date,
            a.appointment_time,
            a.reason,
            a.status
        FROM appointments a
        JOIN patients p
            ON a.patient_id = p.patient_id
        JOIN doctors d
            ON a.doctor_id = d.doctor_id
        ORDER BY a.appointment_id DESC
        """

        appointments = fetch_all(query)

        for appointment in appointments:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    appointment["appointment_id"],
                    appointment["patient_name"],
                    appointment["doctor_name"],
                    appointment["appointment_date"],
                    appointment["appointment_time"],
                    appointment["reason"],
                    appointment["status"]
                )
            )