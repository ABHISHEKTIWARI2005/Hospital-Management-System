import tkinter as tk
from doctors.add_doctor import AddDoctorPage
from doctors.view_doctor import ViewDoctorPage
from doctors.search_doctor import SearchDoctorPage
from doctors.update_doctor import UpdateDoctorPage
from doctors.delete_doctor import DeleteDoctorPage


class DoctorsPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Doctors Management",
            font=("Arial", 24, "bold"),
            bg="white"
        ).pack(pady=20)

        tk.Button(
            self.frame,
            text="Add Doctor",
            width=20,
            height=2,
            command=self.open_add_doctor
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="View Doctors",
            width=20,
            height=2,
            command=self.open_view_doctor
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Search Doctor",
            width=20,
            height=2,
             command=self.open_search_doctor
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Update Doctor",
            width=20,
            height=2,
            command=self.open_update_doctor
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Delete Doctor",
            width=20,
            height=2,
            command=self.open_delete_doctor
        ).pack(pady=10)

    def open_add_doctor(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        AddDoctorPage(self.parent)

    def open_view_doctor(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        ViewDoctorPage(self.parent) 

    def open_search_doctor(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        SearchDoctorPage(self.parent)

    def open_update_doctor(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        UpdateDoctorPage(self.parent)

    def open_delete_doctor(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        DeleteDoctorPage(self.parent)               