import tkinter as tk
from tkinter import messagebox

from database import fetch_one


class SearchBillPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Search Bill",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(
            self.frame,
            bg="white"
        )
        search_frame.pack(pady=20)

        tk.Label(
            search_frame,
            text="Bill ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.bill_id = tk.Entry(
            search_frame,
            width=25
        )
        self.bill_id.grid(row=0, column=1, padx=10)

        tk.Button(
            search_frame,
            text="Search",
            bg="#003366",
            fg="white",
            width=15,
            command=self.search_bill
        ).grid(row=0, column=2, padx=10)

        self.result = tk.Text(
            self.frame,
            width=90,
            height=20,
            font=("Consolas", 11)
        )
        self.result.pack(pady=20)

    def search_bill(self):

        self.result.delete("1.0", tk.END)

        query = """
        SELECT *
        FROM bills
        WHERE bill_id = ?
        """

        bill = fetch_one(
            query,
            (self.bill_id.get(),)
        )

        if not bill:

            messagebox.showerror(
                "Error",
                "Bill Not Found."
            )
            return

        text = f"""
Bill ID            : {bill['bill_id']}
Patient ID         : {bill['patient_id']}
Appointment ID     : {bill['appointment_id']}

Consultation Fee   : {bill['consultation_fee']}
Medicine Fee       : {bill['medicine_fee']}
Lab Fee            : {bill['lab_fee']}
Room Charge        : {bill['room_charge']}
Other Charge       : {bill['other_charge']}

Discount           : {bill['discount']}
GST                : {bill['gst']}

Total Amount       : {bill['total_amount']}

Payment Mode       : {bill['payment_mode']}
Payment Status     : {bill['payment_status']}

Bill Date          : {bill['bill_date']}
"""

        self.result.insert(
            tk.END,
            text
        )