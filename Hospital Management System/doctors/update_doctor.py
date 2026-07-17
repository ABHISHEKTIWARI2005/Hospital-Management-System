import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from database import fetch_one
from database import execute_query

class UpdateDoctorPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Update Doctor",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Doctor ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.doctor_id = tk.Entry(
            search_frame,
            width=20
        )
        self.doctor_id.grid(row=0, column=1, padx=10)

        tk.Button(
            search_frame,
            text="Search",
            bg="green",
            fg="white",
            width=15,
            command=self.search_doctor
        ).grid(row=0, column=2, padx=10)

        self.form = tk.Frame(self.frame, bg="white")
        self.form.pack(pady=20)

        # Doctor Name
        tk.Label(
           self.form,
           text="Doctor Name",
           bg="white",
           font=("Arial", 12)
        ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

        self.name = tk.Entry(self.form, width=35)
        self.name.grid(row=0, column=1)


        # Qualification
        tk.Label(
           self.form,
           text="Qualification",
           bg="white",
           font=("Arial", 12)
        ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.qualification = tk.Entry(self.form, width=35)
        self.qualification.grid(row=1, column=1)


        # Specialization
        tk.Label(
        self.form,
        text="Specialization",
        bg="white",
        font=("Arial", 12)
        ).grid(row=2, column=0, padx=10, pady=8, sticky="w")

        self.specialization = tk.Entry(self.form, width=35)
        self.specialization.grid(row=2, column=1)


        # Department
        tk.Label(
        self.form,
        text="Department",
        bg="white",
        font=("Arial", 12)
        ).grid(row=3, column=0, padx=10, pady=8, sticky="w")

        self.department = tk.Entry(self.form, width=35)
        self.department.grid(row=3, column=1)


        # Experience
        tk.Label(
        self.form,
        text="Experience",
        bg="white",
        font=("Arial", 12)
        ).grid(row=4, column=0, padx=10, pady=8, sticky="w")

        self.experience = tk.Entry(self.form, width=35)
        self.experience.grid(row=4, column=1)


        # Mobile
        tk.Label(
        self.form,
        text="Mobile",
        bg="white",
        font=("Arial", 12)
        ).grid(row=5, column=0, padx=10, pady=8, sticky="w")

        self.mobile = tk.Entry(self.form, width=35)
        self.mobile.grid(row=5, column=1)


        # Email
        tk.Label(
        self.form,
        text="Email",
        bg="white",
        font=("Arial", 12)
        ).grid(row=6, column=0, padx=10, pady=8, sticky="w")

        self.email = tk.Entry(self.form, width=35)
        self.email.grid(row=6, column=1)


        # Consultation Fee
        tk.Label(
        self.form,
        text="Consultation Fee",
        bg="white",
        font=("Arial", 12)
        ).grid(row=7, column=0, padx=10, pady=8, sticky="w")

        self.fee = tk.Entry(self.form, width=35)
        self.fee.grid(row=7, column=1)


        # Availability
        tk.Label(
        self.form,
        text="Availability",
        bg="white",
        font=("Arial", 12)
        ).grid(row=8, column=0, padx=10, pady=8, sticky="w")

        self.availability = ttk.Combobox(
            self.form,
            values=[
                "Available",
                "Not Available"
            ],
            state="readonly",
            width=32
        )
        self.availability.grid(row=8, column=1)

        button_frame = tk.Frame(self.frame, bg="white")
        button_frame.pack(pady=20)

        tk.Button(
           button_frame,
           text="Update",
           bg="green",
           fg="white",
           width=15,
           command=self.update_doctor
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


    def search_doctor(self):

        query = """
        SELECT *
        FROM doctors
        WHERE doctor_id = ?
        """

        doctor = fetch_one(
            query,
            (self.doctor_id.get(),)
        )

        if not doctor:

            messagebox.showerror(
                 "Error",
                 "Doctor Not Found"
            )
            return

        self.clear_fields()

        self.name.insert(0, doctor["name"])
        self.qualification.insert(0, doctor["qualification"])
        self.specialization.insert(0, doctor["specialization"])
        self.department.insert(0, doctor["department"])
        self.experience.insert(0, doctor["experience"])
        self.mobile.insert(0, doctor["mobile"])
        self.email.insert(0, doctor["email"])
        self.fee.insert(0, doctor["consultation_fee"])
        self.availability.set(doctor["availability"])

    def update_doctor(self):

        query = """
        UPDATE doctors
        SET
            name = ?,
            qualification = ?,
            specialization = ?,
            department = ?,
            experience = ?,
            mobile = ?,
            email = ?,
            consultation_fee = ?,
            availability = ?
        WHERE doctor_id = ?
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
            self.doctor_id.get()
        )

        if execute_query(query, values):

            messagebox.showinfo(
                "Success",
                "Doctor Updated Successfully."
            )

        else:

            messagebox.showerror(
                "Error",
                "Unable to Update Doctor."
            )    

