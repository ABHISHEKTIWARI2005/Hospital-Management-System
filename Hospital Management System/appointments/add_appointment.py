import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import execute_query
from database import fetch_all

class AddAppointmentPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Add Appointment",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        self.form = tk.Frame(self.frame, bg="white")
        self.form.pack(pady=20)

        # ===========================
        # Patient
        # ===========================

        tk.Label(
            self.form,
            text="Patient",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.patient = ttk.Combobox(
            self.form,
            width=32,
            state="readonly"
        )
        self.patient.grid(row=0, column=1)

        # ===========================
        # Doctor
        # ===========================

        tk.Label(
            self.form,
            text="Doctor",
            bg="white",
            font=("Arial", 12)
        ).grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.doctor = ttk.Combobox(
            self.form,
            width=32,
            state="readonly"
        )
        self.doctor.grid(row=1, column=1)

        # ===========================
        # Appointment Date
        # ===========================

        tk.Label(
            self.form,
            text="Appointment Date",
            bg="white",
            font=("Arial", 12)
        ).grid(row=2, column=0, padx=10, pady=10, sticky="w")

        self.date = tk.Entry(
            self.form,
            width=35
        )
        self.date.grid(row=2, column=1)

        # ===========================
        # Appointment Time
        # ===========================

        tk.Label(
            self.form,
            text="Appointment Time",
            bg="white",
            font=("Arial", 12)
        ).grid(row=3, column=0, padx=10, pady=10, sticky="w")

        self.time = tk.Entry(
            self.form,
            width=35
        )
        self.time.grid(row=3, column=1)

        # ===========================
        # Reason
        # ===========================

        tk.Label(
            self.form,
            text="Reason",
            bg="white",
            font=("Arial", 12)
        ).grid(row=4, column=0, padx=10, pady=10, sticky="w")

        self.reason = tk.Entry(
            self.form,
            width=35
        )
        self.reason.grid(row=4, column=1)

        # ===========================
        # Status
        # ===========================

        tk.Label(
            self.form,
            text="Status",
            bg="white",
            font=("Arial", 12)
        ).grid(row=5, column=0, padx=10, pady=10, sticky="w")

        self.status = ttk.Combobox(
            self.form,
            values=[
                "Scheduled",
                "Completed",
                "Cancelled"
            ],
            state="readonly",
            width=32
        )
        self.status.grid(row=5, column=1)
        self.status.current(0)

        # ===========================
        # Buttons
        # ===========================

        button_frame = tk.Frame(
            self.frame,
            bg="white"
        )
        button_frame.pack(pady=20)

        tk.Button(
            button_frame,
            text="Save",
            bg="green",
            fg="white",
            width=15,
            command=self.save_appointment
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="Clear",
            bg="red",
            fg="white",
            width=15,
            command=self.clear_fields
        ).grid(row=0, column=1, padx=10)

        self.load_patients()
        self.load_doctors()

    def load_patients(self):

        query = """
        SELECT
            patient_id,
            name
        FROM patients
        ORDER BY name
        """

        patients = fetch_all(query)
        

        patient_list = []

        for patient in patients:
            patient_list.append(
                f"{patient['patient_id']} - {patient['name']}"
            )

        self.patient["values"] = patient_list

        if patient_list:
            self.patient.current(0)

    def load_doctors(self):

        query = """
        SELECT
            doctor_id,
            name
        FROM doctors
        ORDER BY name
        """

        doctors = fetch_all(query)
        

        doctor_list = []

        for doctor in doctors:

            doctor_list.append(
                f"{doctor['doctor_id']} - {doctor['name']}"
            )

        self.doctor["values"] = doctor_list

        if doctor_list:
            self.doctor.current(0) 

    def clear_fields(self):

        self.patient.set("")
        self.doctor.set("")
        self.date.delete(0, tk.END)
        self.time.delete(0, tk.END)
        self.reason.delete(0, tk.END)
        self.status.current(0)

        self.load_patients()
        self.load_doctors()


    def save_appointment(self):

        if (
            self.patient.get() == "" or
            self.doctor.get() == "" or
            self.date.get() == "" or
            self.time.get() == "" or
            self.reason.get() == ""
        ):

            messagebox.showerror(
                "Error",
                "Please Fill All Fields."
            )
            return

        patient_id = self.patient.get().split(" - ")[0]
        doctor_id = self.doctor.get().split(" - ")[0]

        query = """
        INSERT INTO appointments
        (
            patient_id,
            doctor_id,
            appointment_date,
            appointment_time,
            reason,
            status,
            remarks
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?)
        """

        values = (

            patient_id,

            doctor_id,

            self.date.get(),

            self.time.get(),

            self.reason.get(),

            self.status.get(),

            ""

        )

        if execute_query(query, values):

            messagebox.showinfo(
                "Success",
                "Appointment Added Successfully."
            )

            self.clear_fields()

        else:

            messagebox.showerror(
                "Error",
                "Unable To Save Appointment."
            )                      