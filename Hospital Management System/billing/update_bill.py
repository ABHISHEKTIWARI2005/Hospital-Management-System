import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import fetch_one
from database import execute_query


class UpdateBillPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Update Bill",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Bill ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.bill_id = tk.Entry(search_frame, width=20)
        self.bill_id.grid(row=0, column=1)

        tk.Button(
            search_frame,
            text="Search",
            bg="#003366",
            fg="white",
            command=self.search_bill
        ).grid(row=0, column=2, padx=10)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=20)

        labels = [
            "Consultation Fee",
            "Medicine Fee",
            "Lab Fee",
            "Room Charge",
            "Other Charge",
            "Discount",
            "GST",
            "Payment Mode",
            "Payment Status",
            "Bill Date"
        ]

        self.entries = {}

        for i, label in enumerate(labels):

            tk.Label(
                form,
                text=label,
                bg="white",
                font=("Arial", 11)
            ).grid(row=i, column=0, sticky="w", padx=10, pady=5)

            if label == "Payment Mode":

                widget = ttk.Combobox(
                    form,
                    values=["Cash", "Card", "UPI", "Net Banking"],
                    state="readonly",
                    width=28
                )

            elif label == "Payment Status":

                widget = ttk.Combobox(
                    form,
                    values=["Paid", "Pending"],
                    state="readonly",
                    width=28
                )

            else:

                widget = tk.Entry(
                    form,
                    width=32
                )

            widget.grid(row=i, column=1, padx=10)

            self.entries[label] = widget

        tk.Button(
            self.frame,
            text="Update Bill",
            bg="green",
            fg="white",
            width=20,
            command=self.update_bill
        ).pack(pady=20)

    def search_bill(self):

        bill = fetch_one(
            "SELECT * FROM bills WHERE bill_id=?",
            (self.bill_id.get(),)
        )

        if not bill:

            messagebox.showerror(
                "Error",
                "Bill Not Found."
            )
            return

        data = {
            "Consultation Fee": bill["consultation_fee"],
            "Medicine Fee": bill["medicine_fee"],
            "Lab Fee": bill["lab_fee"],
            "Room Charge": bill["room_charge"],
            "Other Charge": bill["other_charge"],
            "Discount": bill["discount"],
            "GST": bill["gst"],
            "Payment Mode": bill["payment_mode"],
            "Payment Status": bill["payment_status"],
            "Bill Date": bill["bill_date"]
        }

        for key, value in data.items():

            widget = self.entries[key]

            if isinstance(widget, ttk.Combobox):
                widget.set(str(value))
            else:
                widget.delete(0, tk.END)
                widget.insert(0, str(value))

    def update_bill(self):

        consultation = float(self.entries["Consultation Fee"].get())
        medicine = float(self.entries["Medicine Fee"].get())
        lab = float(self.entries["Lab Fee"].get())
        room = float(self.entries["Room Charge"].get())
        other = float(self.entries["Other Charge"].get())
        discount = float(self.entries["Discount"].get())
        gst = float(self.entries["GST"].get())

        total = (
            consultation +
            medicine +
            lab +
            room +
            other -
            discount +
            gst
        )

        query = """
        UPDATE bills
        SET
            consultation_fee=?,
            medicine_fee=?,
            lab_fee=?,
            room_charge=?,
            other_charge=?,
            discount=?,
            gst=?,
            total_amount=?,
            payment_mode=?,
            payment_status=?,
            bill_date=?
        WHERE bill_id=?
        """

        values = (

            consultation,
            medicine,
            lab,
            room,
            other,
            discount,
            gst,
            total,

            self.entries["Payment Mode"].get(),
            self.entries["Payment Status"].get(),
            self.entries["Bill Date"].get(),

            self.bill_id.get()

        )

        if execute_query(query, values):

            messagebox.showinfo(
                "Success",
                "Bill Updated Successfully."
            )

        else:

            messagebox.showerror(
                "Error",
                "Unable To Update Bill."
            )