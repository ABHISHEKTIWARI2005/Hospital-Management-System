import tkinter as tk
from tkinter import messagebox

from database import fetch_one


class SearchAppointmentPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Search Appointment",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=20)

        tk.Label(
            search_frame,
            text="Appointment ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.appointment_id = tk.Entry(
            search_frame,
            width=25
        )
        self.appointment_id.grid(row=0, column=1, padx=10)

        tk.Button(
            search_frame,
            text="Search",
            bg="#003366",
            fg="white",
            width=15,
            command=self.search_appointment
        ).grid(row=0, column=2, padx=10)

        self.result = tk.Text(
            self.frame,
            width=80,
            height=15,
            font=("Arial", 11)
        )
        self.result.pack(pady=20)

    def search_appointment(self):

        self.result.delete("1.0", tk.END)

        query = """
        SELECT
            a.appointment_id,
            p.name AS patient_name,
            d.name AS doctor_name,
            a.appointment_date,
            a.appointment_time,
            a.reason,
            a.status,
            a.remarks
        FROM appointments a
        JOIN patients p
            ON a.patient_id = p.patient_id
        JOIN doctors d
            ON a.doctor_id = d.doctor_id
        WHERE a.appointment_id = ?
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

        data = f"""
Appointment ID : {appointment['appointment_id']}

Patient : {appointment['patient_name']}

Doctor : {appointment['doctor_name']}

Date : {appointment['appointment_date']}

Time : {appointment['appointment_time']}

Reason : {appointment['reason']}

Status : {appointment['status']}

Remarks : {appointment['remarks']}
"""

        self.result.insert(tk.END, data)