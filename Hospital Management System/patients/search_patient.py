import tkinter as tk
from tkinter import ttk
from database import fetch_all


class SearchPatientPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Search Patient",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Enter Name / Phone",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.keyword = tk.Entry(
            search_frame,
            width=40
        )
        self.keyword.grid(row=0, column=1, padx=10)

        tk.Button(
            search_frame,
            text="Search",
            bg="green",
            fg="white",
            width=15,
            command=self.search_patient
        ).grid(row=0, column=2, padx=10)

        columns = (
            "ID",
            "Name",
            "Age",
            "Gender",
            "Phone",
            "Disease"
        )

        self.tree = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.pack(fill="both", expand=True, padx=20, pady=20)

    def search_patient(self):

        keyword = self.keyword.get().strip()

        # Purane records hatao
        for item in self.tree.get_children():
            self.tree.delete(item)

        query = """
        SELECT
            patient_id,
            name,
            age,
            gender,
            mobile,
            disease
        FROM patients
        WHERE
            name LIKE ?
            OR mobile LIKE ?
        """

        patients = fetch_all(
            query,
            (
                f"%{keyword}%",
                f"%{keyword}%"
            )
        )

        for patient in patients:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    patient["patient_id"],
                    patient["name"],
                    patient["age"],
                    patient["gender"],
                    patient["mobile"],
                    patient["disease"]
                )
            )