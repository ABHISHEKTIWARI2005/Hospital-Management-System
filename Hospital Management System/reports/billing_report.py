import tkinter as tk
from tkinter import ttk

from database import fetch_all


class BillingReportPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Billing Report",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        columns = (
            "Bill ID",
            "Patient ID",
            "Appointment ID",
            "Total Amount",
            "Payment Mode",
            "Payment Status",
            "Bill Date"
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
            bill_id,
            patient_id,
            appointment_id,
            total_amount,
            payment_mode,
            payment_status,
            bill_date
        FROM bills
        ORDER BY bill_id DESC
        """

        bills = fetch_all(query)

        for row in self.tree.get_children():
            self.tree.delete(row)

        for bill in bills:

            self.tree.insert(
                "",
                tk.END,
                values=(
                    bill["bill_id"],
                    bill["patient_id"],
                    bill["appointment_id"],
                    bill["total_amount"],
                    bill["payment_mode"],
                    bill["payment_status"],
                    bill["bill_date"]
                )
            )