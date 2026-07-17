import tkinter as tk
from tkinter import ttk
from database import fetch_all, execute_query


class UpdatePatientPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Update Patient",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Patient ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.patient_id = tk.Entry(
            search_frame,
            width=20
        )
        self.patient_id.grid(row=0, column=1, padx=10)

        tk.Button(
            search_frame,
            text="Load",
            bg="blue",
            fg="white",
            width=15,
            command=self.load_patient
        ).grid(row=0, column=2, padx=10)

        form = tk.Frame(self.frame, bg="white")
        form.pack(pady=20)

        tk.Label(form, text="Name", bg="white").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        self.name = tk.Entry(form, width=35)
        self.name.grid(row=0, column=1)

        tk.Label(form, text="Age", bg="white").grid(row=1, column=0, padx=10, pady=8, sticky="w")
        self.age = tk.Entry(form, width=35)
        self.age.grid(row=1, column=1)

        tk.Label(form, text="Gender", bg="white").grid(row=2, column=0, padx=10, pady=8, sticky="w")
        self.gender = ttk.Combobox(
            form,
            values=["Male", "Female", "Other"],
            state="readonly",
            width=32
        )
        self.gender.grid(row=2, column=1)

        tk.Label(form, text="Phone", bg="white").grid(row=3, column=0, padx=10, pady=8, sticky="w")
        self.phone = tk.Entry(form, width=35)
        self.phone.grid(row=3, column=1)

        tk.Label(form, text="Disease", bg="white").grid(row=4, column=0, padx=10, pady=8, sticky="w")
        self.disease = tk.Entry(form, width=35)
        self.disease.grid(row=4, column=1)

        tk.Label(form, text="Address", bg="white").grid(row=5, column=0, padx=10, pady=8, sticky="w")
        self.address = tk.Entry(form, width=35)
        self.address.grid(row=5, column=1)

        tk.Button(
            self.frame,
            text="Update Patient",
            bg="green",
            fg="white",
            width=20,
            command=self.update_patient
        ).pack(pady=20)

    def load_patient(self):

        patient_id = self.patient_id.get().strip()

        if patient_id == "":
            return

        query = """
        SELECT
            name,
            age,
            gender,
            mobile,
            disease,
            address
        FROM patients
        WHERE patient_id = ?
        """

        patient = fetch_all(query, (patient_id,))

        if len(patient) == 0:
            return

        patient = patient[0]

        self.name.delete(0, tk.END)
        self.age.delete(0, tk.END)
        self.phone.delete(0, tk.END)
        self.disease.delete(0, tk.END)
        self.address.delete(0, tk.END)

        self.name.insert(0, patient["name"])
        self.age.insert(0, patient["age"])
        self.gender.set(patient["gender"])
        self.phone.insert(0, patient["mobile"])
        self.disease.insert(0, patient["disease"])
        self.address.insert(0, patient["address"]) 

    def update_patient(self):

        patient_id = self.patient_id.get().strip()

        query = """
        UPDATE patients
        SET
            name = ?,
            age = ?,
            gender = ?,
            mobile = ?,
            disease = ?,
            address = ?
        WHERE patient_id = ?
        """

        values = (
            self.name.get(),
            self.age.get(),
            self.gender.get(),
            self.phone.get(),
            self.disease.get(),
            self.address.get(),
            patient_id
        )

        if execute_query(query, values):
            from tkinter import messagebox
            messagebox.showinfo(
                "Success",
                "Patient Updated Successfully."
            )
        else:
            from tkinter import messagebox
            messagebox.showerror(
                "Error",
                "Unable to Update Patient."
            )     