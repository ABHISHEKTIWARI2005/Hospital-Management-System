import tkinter as tk
from patients.add_patient import AddPatientPage
from patients.view_patient import ViewPatientPage
from patients.search_patient import SearchPatientPage
from patients.update_patient import UpdatePatientPage
from patients.delete_patient import DeletePatientPage


class PatientsPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Patients Management",
            font=("Arial", 24, "bold"),
            bg="white"
        ).pack(pady=20)

        tk.Button(
            self.frame,
            text="Add Patient",
            width=20,
            height=2,
            command=self.open_add_patient
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="View Patients",
            width=20,
            height=2,
            command=self.open_view_patient
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Search Patient",
            width=20,
            height=2,
            command=self.open_search_patient
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Update Patient",
            width=20,
            height=2,
            command=self.open_update_patient
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Delete Patient",
            width=20,
            height=2,
            command=self.open_delete_patient
        ).pack(pady=10)

    def open_add_patient(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        AddPatientPage(self.parent)  

    def open_view_patient(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        ViewPatientPage(self.parent)

    def open_search_patient(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        SearchPatientPage(self.parent) 

    def open_update_patient(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        UpdatePatientPage(self.parent) 

    def open_delete_patient(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        DeletePatientPage(self.parent)    

    

