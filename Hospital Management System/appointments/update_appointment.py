import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import fetch_one
from database import fetch_all
from database import execute_query


class UpdateAppointmentPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Update Appointment",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        # ==========================
        # Search Frame
        # ==========================

        search_frame = tk.Frame(
            self.frame,
            bg="white"
        )

        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Appointment ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.appointment_id = tk.Entry(
            search_frame,
            width=20
        )

        self.appointment_id.grid(
            row=0,
            column=1,
            padx=10
        )

        tk.Button(
            search_frame,
            text="Search",
            bg="#003366",
            fg="white",
            width=15,
            command=self.search_appointment
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        # ==========================
        # Form
        # ==========================

        self.form = tk.Frame(
            self.frame,
            bg="white"
        )

        self.form.pack(pady=20)

        # Patient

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

        # Doctor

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

        # Date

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

        # Time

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

        # Reason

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

        # Status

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

        self.load_patients()
        self.load_doctors()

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
            text="Update",
            bg="green",
            fg="white",
            width=15,
            command=self.update_appointment
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="Clear",
            bg="red",
            fg="white",
            width=15,
            command=self.clear_fields
        ).grid(row=0, column=1, padx=10)

    def load_patients(self):

        query = """
        SELECT patient_id, name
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

    def load_doctors(self):

        query = """
        SELECT doctor_id, name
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

    def search_appointment(self):

        query = """
        SELECT *
        FROM appointments
        WHERE appointment_id = ?
        """

        appointment = fetch_one(
            query,
            (self.appointment_id.get(),)
        )

        if not appointment:

            messagebox.showerror(
                "Error",
                "Appointment Not Found."
            )
            return

        patient_value = ""

        for item in self.patient["values"]:
            if item.startswith(str(appointment["patient_id"]) + " -"):
                patient_value = item
                break

        doctor_value = ""

        for item in self.doctor["values"]:
            if item.startswith(str(appointment["doctor_id"]) + " -"):
                doctor_value = item
                break

        self.patient.set(patient_value)
        self.doctor.set(doctor_value)

        self.date.delete(0, tk.END)
        self.date.insert(0, appointment["appointment_date"])

        self.time.delete(0, tk.END)
        self.time.insert(0, appointment["appointment_time"])

        self.reason.delete(0, tk.END)
        self.reason.insert(0, appointment["reason"])

        self.status.set(appointment["status"])

    def clear_fields(self):

        self.appointment_id.delete(0, tk.END)

        self.patient.set("")
        self.doctor.set("")

        self.date.delete(0, tk.END)
        self.time.delete(0, tk.END)
        self.reason.delete(0, tk.END)

        if self.status["values"]:
            self.status.current(0)

    def update_appointment(self):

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
        UPDATE appointments
        SET
            patient_id = ?,
            doctor_id = ?,
            appointment_date = ?,
            appointment_time = ?,
            reason = ?,
            status = ?
        WHERE appointment_id = ?
        """

        values = (
            patient_id,
            doctor_id,
            self.date.get(),
            self.time.get(),
            self.reason.get(),
            self.status.get(),
            self.appointment_id.get()
        )

        if execute_query(query, values):

            messagebox.showinfo(
                "Success",
                "Appointment Updated Successfully."
            )

        else:

            messagebox.showerror(
                "Error",
                "Unable To Update Appointment."
            )