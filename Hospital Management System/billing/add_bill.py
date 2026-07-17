import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import fetch_all
from database import execute_query


class AddBillPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Add Bill",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        self.form = tk.Frame(
            self.frame,
            bg="white"
        )

        self.form.pack(pady=20)

        # ==========================
        # Patient
        # ==========================

        tk.Label(
            self.form,
            text="Patient",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

        self.patient = ttk.Combobox(
            self.form,
            width=35,
            state="readonly"
        )

        self.patient.grid(row=0, column=1)

        # ==========================
        # Appointment
        # ==========================

        tk.Label(
            self.form,
            text="Appointment",
            bg="white",
            font=("Arial", 12)
        ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.appointment = ttk.Combobox(
            self.form,
            width=35,
            state="readonly"
        )

        self.appointment.grid(row=1, column=1)

        # ==========================
        # Consultation Fee
        # ==========================

        tk.Label(
            self.form,
            text="Consultation Fee",
            bg="white",
            font=("Arial", 12)
        ).grid(row=2, column=0, padx=10, pady=8, sticky="w")

        self.consultation = tk.Entry(
            self.form,
            width=38
        )

        self.consultation.grid(row=2, column=1)

        # ==========================
        # Medicine Fee
        # ==========================

        tk.Label(
            self.form,
            text="Medicine Fee",
            bg="white",
            font=("Arial", 12)
        ).grid(row=3, column=0, padx=10, pady=8, sticky="w")

        self.medicine = tk.Entry(
            self.form,
            width=38
        )

        self.medicine.grid(row=3, column=1)

        # ==========================
        # Lab Fee
        # ==========================

        tk.Label(
            self.form,
            text="Lab Fee",
            bg="white",
            font=("Arial", 12)
        ).grid(row=4, column=0, padx=10, pady=8, sticky="w")

        self.lab = tk.Entry(
            self.form,
            width=38
        )

        self.lab.grid(row=4, column=1)

        # ==========================
        # Room Charge
        # ==========================

        tk.Label(
            self.form,
            text="Room Charge",
            bg="white",
            font=("Arial", 12)
        ).grid(row=5, column=0, padx=10, pady=8, sticky="w")

        self.room = tk.Entry(
            self.form,
            width=38
        )

        self.room.grid(row=5, column=1)

        # ==========================
        # Other Charge
        # ==========================

        tk.Label(
            self.form,
            text="Other Charge",
            bg="white",
            font=("Arial", 12)
        ).grid(row=6, column=0, padx=10, pady=8, sticky="w")

        self.other = tk.Entry(
            self.form,
            width=38
        )

        self.other.grid(row=6, column=1)

        # ==========================
        # Discount
        # ==========================

        tk.Label(
            self.form,
            text="Discount",
            bg="white",
            font=("Arial", 12)
        ).grid(row=7, column=0, padx=10, pady=8, sticky="w")

        self.discount = tk.Entry(
            self.form,
            width=38
        )

        self.discount.grid(row=7, column=1)

        # ==========================
        # GST
        # ==========================

        tk.Label(
            self.form,
            text="GST",
            bg="white",
            font=("Arial", 12)
        ).grid(row=8, column=0, padx=10, pady=8, sticky="w")

        self.gst = tk.Entry(
            self.form,
            width=38
        )

        self.gst.grid(row=8, column=1)

        # ==========================
        # Total Amount
        # ==========================

        tk.Label(
            self.form,
            text="Total Amount",
            bg="white",
            font=("Arial", 12)
        ).grid(row=9, column=0, padx=10, pady=8, sticky="w")

        self.total = tk.Entry(
            self.form,
            width=38,
            state="readonly"
        )

        self.total.grid(row=9, column=1)

        # ==========================
        # Payment Mode
        # ==========================

        tk.Label(
            self.form,
            text="Payment Mode",
            bg="white",
            font=("Arial", 12)
        ).grid(row=10, column=0, padx=10, pady=8, sticky="w")

        self.payment_mode = ttk.Combobox(
            self.form,
            values=["Cash", "UPI", "Card", "Net Banking"],
            width=35,
            state="readonly"
        )
        self.payment_mode.grid(row=10, column=1)
        self.payment_mode.current(0)

        # ==========================
        # Payment Status
        # ==========================

        tk.Label(
            self.form,
            text="Payment Status",
            bg="white",
            font=("Arial", 12)
        ).grid(row=11, column=0, padx=10, pady=8, sticky="w")

        self.payment_status = ttk.Combobox(
            self.form,
            values=["Paid", "Pending"],
            width=35,
            state="readonly"
        )
        self.payment_status.grid(row=11, column=1)
        self.payment_status.current(0)

        # ==========================
        # Bill Date
        # ==========================

        tk.Label(
            self.form,
            text="Bill Date",
            bg="white",
            font=("Arial", 12)
        ).grid(row=12, column=0, padx=10, pady=8, sticky="w")

        self.bill_date = tk.Entry(
            self.form,
            width=38
        )
        self.bill_date.grid(row=12, column=1)

        # ==========================
        # Buttons
        # ==========================

        button_frame = tk.Frame(
            self.frame,
            bg="white"
        )
        button_frame.pack(pady=20)

        tk.Button(
            button_frame,
            text="Calculate Total",
            bg="#003366",
            fg="white",
            width=18,
            command=self.calculate_total
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="Save",
            bg="green",
            fg="white",
            width=15,
            command=self.save_bill
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            button_frame,
            text="Clear",
            bg="red",
            fg="white",
            width=15,
            command=self.clear_fields
        ).grid(row=0, column=2, padx=10)

        self.load_patients()
        self.load_appointments()

    def load_patients(self):

        patients = fetch_all("""
            SELECT patient_id, name
            FROM patients
            ORDER BY name
        """)

        patient_list = [
            f"{row['patient_id']} - {row['name']}"
            for row in patients
        ]

        self.patient["values"] = patient_list

        if patient_list:
            self.patient.current(0)

    def load_appointments(self):

        appointments = fetch_all("""
            SELECT appointment_id
            FROM appointments
            ORDER BY appointment_id
        """)

        print("Appointments :", appointments)
        
        appointment_list = [
            str(row["appointment_id"])
            for row in appointments
        ]

        self.appointment["values"] = appointment_list

        if appointment_list:
            self.appointment.current(0)

    def calculate_total(self):

        try:

            consultation = float(self.consultation.get() or 0)
            medicine = float(self.medicine.get() or 0)
            lab = float(self.lab.get() or 0)
            room = float(self.room.get() or 0)
            other = float(self.other.get() or 0)
            discount = float(self.discount.get() or 0)
            gst = float(self.gst.get() or 0)

            total = (
                consultation
                + medicine
                + lab
                + room
                + other
                - discount
                + gst
            )

            self.total.config(state="normal")
            self.total.delete(0, tk.END)
            self.total.insert(0, str(total))
            self.total.config(state="readonly")

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter valid numeric values."
            )

    def clear_fields(self):

        self.consultation.delete(0, tk.END)
        self.medicine.delete(0, tk.END)
        self.lab.delete(0, tk.END)
        self.room.delete(0, tk.END)
        self.other.delete(0, tk.END)
        self.discount.delete(0, tk.END)
        self.gst.delete(0, tk.END)
        self.bill_date.delete(0, tk.END)

        self.total.config(state="normal")
        self.total.delete(0, tk.END)
        self.total.config(state="readonly")

    def save_bill(self):

        self.calculate_total()

        query = """
        INSERT INTO bills
        (
            patient_id,
            appointment_id,
            consultation_fee,
            medicine_fee,
            lab_fee,
            room_charge,
            other_charge,
            discount,
            gst,
            total_amount,
            payment_mode,
            payment_status,
            bill_date
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        values = (

            self.patient.get().split(" - ")[0],

            self.appointment.get(),

            self.consultation.get(),

            self.medicine.get(),

            self.lab.get(),

            self.room.get(),

            self.other.get(),

            self.discount.get(),

            self.gst.get(),

            self.total.get(),

            self.payment_mode.get(),

            self.payment_status.get(),

            self.bill_date.get()

        )

        if execute_query(query, values):

            messagebox.showinfo(
                "Success",
                "Bill Added Successfully."
            )

            self.clear_fields()

        else:

            messagebox.showerror(
                "Error",
                "Unable To Save Bill."
            )