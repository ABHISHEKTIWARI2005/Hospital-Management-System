import tkinter as tk

from billing.add_bill import AddBillPage
from billing.view_bill import ViewBillPage
from billing.search_bill import SearchBillPage
from billing.update_bill import UpdateBillPage
from billing.delete_bill import DeleteBillPage


class BillingPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Billing Management",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        tk.Button(
            self.frame,
            text="Add Bill",
            width=20,
            height=2,
            command=self.open_add_bill
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="View Bills",
            width=20,
            height=2,
            command=self.open_view_bill
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Search Bill",
            width=20,
            height=2,
            command=self.open_search_bill
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Update Bill",
            width=20,
            height=2,
            command=self.open_update_bill
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Delete Bill",
            width=20,
            height=2,
            command=self.open_delete_bill
        ).pack(pady=10)

    def open_add_bill(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        AddBillPage(self.parent)

    def open_view_bill(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        ViewBillPage(self.parent)

    def open_search_bill(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        SearchBillPage(self.parent)

    def open_update_bill(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        UpdateBillPage(self.parent)

    def open_delete_bill(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        DeleteBillPage(self.parent)