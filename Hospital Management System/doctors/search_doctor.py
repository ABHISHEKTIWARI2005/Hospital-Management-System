import tkinter as tk
from tkinter import ttk
from database import fetch_all


class SearchDoctorPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Search Doctor",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Enter Name / Mobile",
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
            command=self.search_doctor
        ).grid(row=0, column=2, padx=10)

        columns = (
            "ID",
            "Doctor Name",
            "Specialization",
            "Department",
            "Mobile",
            "Availability"
        )

        self.tree = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=170)

        self.tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

    def search_doctor(self):

        keyword = self.keyword.get().strip()

        for item in self.tree.get_children():
            self.tree.delete(item)

        query = """
        SELECT
            doctor_id,
            name,
            specialization,
            department,
            mobile,
            availability
        FROM doctors
        WHERE
            name LIKE ?
            OR mobile LIKE ?
        """

        doctors = fetch_all(
            query,
            (
                f"%{keyword}%",
                f"%{keyword}%"
            )
        )

        for doctor in doctors:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    doctor["doctor_id"],
                    doctor["name"],
                    doctor["specialization"],
                    doctor["department"],
                    doctor["mobile"],
                    doctor["availability"]
                )
            )