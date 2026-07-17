import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from database import execute_query


class AddDoctorPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Add New Doctor",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=20)

        # Doctor Name
        tk.Label(form, text="Doctor Name", bg="white", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.name = tk.Entry(form, width=35)
        self.name.grid(row=0, column=1)

        # Qualification
        tk.Label(form, text="Qualification", bg="white", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.qualification = tk.Entry(form, width=35)
        self.qualification.grid(row=1, column=1)

        # Specialization
        tk.Label(form, text="Specialization", bg="white", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.specialization = tk.Entry(form, width=35)
        self.specialization.grid(row=2, column=1)

        # Department
        tk.Label(form, text="Department", bg="white", font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10, sticky="w")
        self.department = tk.Entry(form, width=35)
        self.department.grid(row=3, column=1)

        # Experience
        tk.Label(form, text="Experience (Years)", bg="white", font=("Arial", 12)).grid(row=4, column=0, padx=10, pady=10, sticky="w")
        self.experience = tk.Entry(form, width=35)
        self.experience.grid(row=4, column=1)

        # Mobile
        tk.Label(form, text="Mobile", bg="white", font=("Arial", 12)).grid(row=5, column=0, padx=10, pady=10, sticky="w")
        self.mobile = tk.Entry(form, width=35)
        self.mobile.grid(row=5, column=1)

        # Email
        tk.Label(form, text="Email", bg="white", font=("Arial", 12)).grid(row=6, column=0, padx=10, pady=10, sticky="w")
        self.email = tk.Entry(form, width=35)
        self.email.grid(row=6, column=1)

        # Consultation Fee
        tk.Label(form, text="Consultation Fee", bg="white", font=("Arial", 12)).grid(row=7, column=0, padx=10, pady=10, sticky="w")
        self.fee = tk.Entry(form, width=35)
        self.fee.grid(row=7, column=1)

        # Availability
        tk.Label(form, text="Availability", bg="white", font=("Arial", 12)).grid(row=8, column=0, padx=10, pady=10, sticky="w")

        self.availability = ttk.Combobox(
            form,
            values=[
                "Available",
                "Not Available"
            ],
            state="readonly",
            width=32
        )
        self.availability.grid(row=8, column=1)
        self.availability.current(0)

        button_frame = tk.Frame(self.frame, bg="white")
        button_frame.pack(pady=20)

        tk.Button(
            button_frame,
            text="Save",
            bg="green",
            fg="white",
            width=15,
            command=self.save_doctor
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
        self.qualification.delete(0, tk.END)
        self.specialization.delete(0, tk.END)
        self.department.delete(0, tk.END)
        self.experience.delete(0, tk.END)
        self.mobile.delete(0, tk.END)
        self.email.delete(0, tk.END)
        self.fee.delete(0, tk.END)

        self.availability.current(0)  

    def save_doctor(self):

        query = """
        INSERT INTO doctors
        (
            name,
            qualification,
            specialization,
            department,
            experience,
            mobile,
            email,
            consultation_fee,
            availability,
            status
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        values = (

            self.name.get(),

            self.qualification.get(),

            self.specialization.get(),

            self.department.get(),

            self.experience.get(),

            self.mobile.get(),

            self.email.get(),

            self.fee.get(),

            self.availability.get(),

            "Available"

        )

        if execute_query(query, values):

            messagebox.showinfo(
                "Success",
                "Doctor Added Successfully."
            )

            self.clear_fields()

        else:

            messagebox.showerror(
                "Error",
                "Unable to Save Doctor."
            )      