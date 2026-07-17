import tkinter as tk
from tkinter import messagebox
from database import fetch_all, execute_query


class DeletePatientPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Delete Patient",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=20)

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

        self.info = tk.Label(
            self.frame,
            text="",
            bg="white",
            justify="left",
            font=("Arial", 12)
        )
        self.info.pack(pady=20)

        tk.Button(
            self.frame,
            text="Delete Patient",
            bg="red",
            fg="white",
            width=20,
            command=self.delete_patient
        ).pack(pady=20)

    def load_patient(self):

        patient_id = self.patient_id.get().strip()

        if patient_id == "":
            return

        query = """
        SELECT
            patient_id,
            name,
            age,
            gender,
            disease,
            mobile,
            address
        FROM patients
        WHERE patient_id = ?
        """

        patient = fetch_all(query, (patient_id,))

        if len(patient) == 0:

            self.info.config(
                text="Patient Not Found!"
            )
            return

        patient = patient[0]

        self.info.config(
            text=
            f"ID : {patient['patient_id']}\n"
            f"Name : {patient['name']}\n"
            f"Age : {patient['age']}\n"
            f"Gender : {patient['gender']}\n"
            f"Disease : {patient['disease']}\n"
            f"Phone : {patient['mobile']}\n"
            f"Address : {patient['address']}"
        )

    def delete_patient(self):

        patient_id = self.patient_id.get().strip()

        if patient_id == "":
            return

        answer = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this patient?"
        )

        if not answer:
            return

        query = """
        DELETE FROM patients
        WHERE patient_id = ?
        """

        if execute_query(query, (patient_id,)):

            messagebox.showinfo(
                "Success",
                "Patient Deleted Successfully."
            )

            self.patient_id.delete(0, tk.END)

            self.info.config(text="")

        else:

            messagebox.showerror(
                "Error",
                "Unable to Delete Patient."
            )