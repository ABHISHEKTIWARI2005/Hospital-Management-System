import tkinter as tk

from appointments.add_appointment import AddAppointmentPage
from appointments.view_appointment import ViewAppointmentPage
from appointments.search_appointment import SearchAppointmentPage
from appointments.update_appointment import UpdateAppointmentPage
from appointments.delete_appointment import DeleteAppointmentPage

class AppointmentsPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Appointments Management",
            font=("Arial", 24, "bold"),
            bg="white"
        ).pack(pady=20)

        tk.Button(
            self.frame,
            text="Add Appointment",
            width=20,
            height=2,
            command=self.open_add_appointment
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="View Appointments",
            width=20,
            height=2,
            command=self.open_view_appointment
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Search Appointment",
            width=20,
            height=2,
            command=self.open_search_appointment
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Update Appointment",
            width=20,
            height=2,
            command=self.open_update_appointment
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Delete Appointment",
            width=20,
            height=2,
            command=self.open_delete_appointment
        ).pack(pady=10)

    def open_add_appointment(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        AddAppointmentPage(self.parent)


    def open_view_appointment(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        ViewAppointmentPage(self.parent)


    def open_search_appointment(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        SearchAppointmentPage(self.parent)


    def open_update_appointment(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        UpdateAppointmentPage(self.parent)


    def open_delete_appointment(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        DeleteAppointmentPage(self.parent)    