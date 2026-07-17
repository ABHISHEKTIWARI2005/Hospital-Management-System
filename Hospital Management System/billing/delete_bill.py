import tkinter as tk
from tkinter import messagebox

from database import fetch_one
from database import execute_query


class DeleteBillPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Delete Bill",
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
            text="Delete",
            bg="red",
            fg="white",
            width=15,
            command=self.delete_bill
        ).grid(row=0, column=2, padx=10)

    def delete_bill(self):

        bill = fetch_one(
            """
            SELECT *
            FROM bills
            WHERE bill_id = ?
            """,
            (self.bill_id.get(),)
        )

        if not bill:

            messagebox.showerror(
                "Error",
                "Bill Not Found."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete Bill ID {bill['bill_id']}?"
        )

        if not confirm:
            return

        query = """
        DELETE FROM bills
        WHERE bill_id = ?
        """

        if execute_query(
            query,
            (self.bill_id.get(),)
        ):

            messagebox.showinfo(
                "Success",
                "Bill Deleted Successfully."
            )

            self.bill_id.delete(0, tk.END)

        else:

            messagebox.showerror(
                "Error",
                "Unable To Delete Bill."
            )