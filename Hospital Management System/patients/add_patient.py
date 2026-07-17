import tkinter as tk
from tkinter import ttk, messagebox

from database import execute_query


class AddPatientPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        title = tk.Label(
            self.frame,
            text="Add New Patient",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        )
        title.pack(pady=20)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=20)

        # Patient Name
        tk.Label(form, text="Patient Name", bg="white", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.name = tk.Entry(form, width=35)
        self.name.grid(row=0, column=1)

        # Age
        tk.Label(form, text="Age", bg="white", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.age = tk.Entry(form, width=35)
        self.age.grid(row=1, column=1)

        # Gender
        tk.Label(form, text="Gender", bg="white", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.gender = ttk.Combobox(
            form,
            values=["Male", "Female", "Other"],
            state="readonly",
            width=32
        )
        self.gender.grid(row=2, column=1)
        self.gender.current(0)

        # Phone
        tk.Label(form, text="Phone", bg="white", font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10, sticky="w")
        self.phone = tk.Entry(form, width=35)
        self.phone.grid(row=3, column=1)

        # Address
        tk.Label(form, text="Address", bg="white", font=("Arial", 12)).grid(row=4, column=0, padx=10, pady=10, sticky="w")
        self.address = tk.Entry(form, width=35)
        self.address.grid(row=4, column=1)

        # Disease
        tk.Label(form, text="Disease", bg="white", font=("Arial", 12)).grid(row=5, column=0, padx=10, pady=10, sticky="w")
        self.disease = tk.Entry(form, width=35)
        self.disease.grid(row=5, column=1)

        # Doctor
        tk.Label(form, text="Doctor", bg="white", font=("Arial", 12)).grid(row=6, column=0, padx=10, pady=10, sticky="w")
        self.doctor = tk.Entry(form, width=35)
        self.doctor.grid(row=6, column=1)

        # Blood Group
        tk.Label(form, text="Blood Group", bg="white", font=("Arial", 12)).grid(row=7, column=0, padx=10, pady=10, sticky="w")
        self.blood = ttk.Combobox(
            form,
            values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
            state="readonly",
            width=32
        )
        self.blood.grid(row=7, column=1)
        self.blood.current(0)

        button_frame = tk.Frame(self.frame, bg="white")
        button_frame.pack(pady=20)

        tk.Button(
            button_frame,
            text="Save",
            bg="green",
            fg="white",
            width=15,
            command=self.save_patient
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="Clear",
            bg="red",
            fg="white",
            width=15,
            command=self.clear_fields
        ).grid(row=0, column=1, padx=10)

    def clear_fields(self):

        self.name.delete(0, tk.END)
        self.age.delete(0, tk.END)
        self.phone.delete(0, tk.END)
        self.address.delete(0, tk.END)
        self.disease.delete(0, tk.END)
        self.doctor.delete(0, tk.END)

        self.gender.current(0)
        self.blood.current(0)

        

    def save_patient(self):

        query = """
        INSERT INTO patients
        (
            name,
            age,
            gender,
            blood_group,
            disease,
            doctor_id,
            mobile,
            email,
            address,
            admission_date,
            status
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        values = (

            self.name.get(),

            self.age.get(),

            self.gender.get(),

            self.blood.get(),

            self.disease.get(),

            self.doctor.get(),

            self.phone.get(),

            "",

            self.address.get(),

            "",

            "Admitted"

        )

        if execute_query(query, values):

            messagebox.showinfo(
                "Success",
                "Patient Added Successfully."
            )

            self.clear_fields()

        else:

            messagebox.showerror(
                "Error",
                "Unable to Save Patient."
            )