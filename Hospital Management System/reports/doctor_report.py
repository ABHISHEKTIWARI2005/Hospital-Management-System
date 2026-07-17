import tkinter as tk
from tkinter import ttk

from database import fetch_all


class DoctorReportPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Doctor Report",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        columns = (
            "Doctor ID",
            "Name",
            "Qualification",
            "Specialization",
            "Department",
            "Experience",
            "Mobile",
            "Fee",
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
            self.tree.column(col, width=130, anchor="center")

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
            doctor_id,
            name,
            qualification,
            specialization,
            department,
            experience,
            mobile,
            consultation_fee,
            status
        FROM doctors
        ORDER BY doctor_id
        """

        doctors = fetch_all(query)

        for row in self.tree.get_children():
            self.tree.delete(row)

        for doctor in doctors:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    doctor["doctor_id"],
                    doctor["name"],
                    doctor["qualification"],
                    doctor["specialization"],
                    doctor["department"],
                    doctor["experience"],
                    doctor["mobile"],
                    doctor["consultation_fee"],
                    doctor["status"]
                )
            )