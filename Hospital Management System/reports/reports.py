import tkinter as tk

from reports.patient_report import PatientReportPage
from reports.doctor_report import DoctorReportPage
from reports.appointment_report import AppointmentReportPage
from reports.billing_report import BillingReportPage


class ReportsPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Reports Management",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        tk.Button(
            self.frame,
            text="Patient Report",
            width=25,
            height=2,
            command=self.open_patient_report
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Doctor Report",
            width=25,
            height=2,
            command=self.open_doctor_report
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Appointment Report",
            width=25,
            height=2,
            command=self.open_appointment_report
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Billing Report",
            width=25,
            height=2,
            command=self.open_billing_report
        ).pack(pady=10)

    def clear(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

    def open_patient_report(self):

        self.clear()
        PatientReportPage(self.parent)

    def open_doctor_report(self):

        self.clear()
        DoctorReportPage(self.parent)

    def open_appointment_report(self):

        self.clear()
        AppointmentReportPage(self.parent)

    def open_billing_report(self):

        self.clear()
        BillingReportPage(self.parent)