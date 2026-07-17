import tkinter as tk
from tkinter import ttk

from database import fetch_all


class AppointmentReportPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Appointment Report",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        columns = (
            "Appointment ID",
            "Patient ID",
            "Doctor ID",
            "Date",
            "Time",
            "Reason",
            "Status"
        )

        self.tree = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")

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
            appointment_id,
            patient_id,
            doctor_id,
            appointment_date,
            appointment_time,
            reason,
            status
        FROM appointments
        ORDER BY appointment_id
        """

        appointments = fetch_all(query)

        for row in self.tree.get_children():
            self.tree.delete(row)

        for appointment in appointments:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    appointment["appointment_id"],
                    appointment["patient_id"],
                    appointment["doctor_id"],
                    appointment["appointment_date"],
                    appointment["appointment_time"],
                    appointment["reason"],
                    appointment["status"]
                )
            )