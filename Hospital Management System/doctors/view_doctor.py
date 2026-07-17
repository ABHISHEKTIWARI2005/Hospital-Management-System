import tkinter as tk
from tkinter import ttk

from database import fetch_all


class ViewDoctorPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="All Doctors",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        columns = (
            "ID",
            "Doctor Name",
            "Qualification",
            "Specialization",
            "Department",
            "Experience",
            "Mobile",
            "Email",
            "Fee",
            "Availability"
        )

        self.tree = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings",
            height=18
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.load_doctors()

    def load_doctors(self):

        query = """
        SELECT
            doctor_id,
            name,
            qualification,
            specialization,
            department,
            experience,
            mobile,
            email,
            consultation_fee,
            availability
        FROM doctors
        """

        doctors = fetch_all(query)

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
                    doctor["email"],
                    doctor["consultation_fee"],
                    doctor["availability"]
                )
            )