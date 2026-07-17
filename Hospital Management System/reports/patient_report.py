import tkinter as tk
from tkinter import ttk

from database import fetch_all


class PatientReportPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Patient Report",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        columns = (
            "Patient ID",
            "Name",
            "Age",
            "Gender",
            "Blood Group",
            "Disease",
            "Mobile",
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
            self.tree.column(col, anchor="center", width=120)

        self.tree.pack(fill="both", expand=True, padx=20, pady=20)

        self.load_data()

    def load_data(self):

        query = """
        SELECT
            patient_id,
            name,
            age,
            gender,
            blood_group,
            disease,
            mobile,
            status
        FROM patients
        ORDER BY patient_id
        """

        patients = fetch_all(query)

        for row in self.tree.get_children():
            self.tree.delete(row)

        for patient in patients:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    patient["patient_id"],
                    patient["name"],
                    patient["age"],
                    patient["gender"],
                    patient["blood_group"],
                    patient["disease"],
                    patient["mobile"],
                    patient["status"]
                )
            )