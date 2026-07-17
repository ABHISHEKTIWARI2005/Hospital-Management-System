import tkinter as tk
from tkinter import ttk

from database import fetch_all


class ViewPatientPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="All Patients",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        columns = (
            "ID",
            "Name",
            "Age",
            "Gender",
            "Blood Group",
            "Disease",
            "Doctor",
            "Phone",
            "Address",
            "Admission Date",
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

            if col == "Address":
                self.tree.column(col, width=220)

            elif col == "Disease":
                self.tree.column(col, width=180)

            elif col == "Admission Date":
                self.tree.column(col, width=150)

            else:
                self.tree.column(col, width=120)

        scroll_x = tk.Scrollbar(
            self.frame,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(xscrollcommand=scroll_x.set)

        self.tree.pack(fill="both", expand=True, padx=20, pady=20)
        scroll_x.pack(fill="x")
        self.load_patients()
    
    def load_patients(self):

        query = """
        SELECT
            patient_id,
            name,
            age,
            gender,
            blood_group,
            disease,
            doctor_id,
            mobile,
            address,
            admission_date,
            status
        FROM patients
        """

        patients = fetch_all(query)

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
                    patient["doctor_id"],
                    patient["mobile"],
                    patient["address"],
                    patient["admission_date"],
                    patient["status"]
                )
            )
            
