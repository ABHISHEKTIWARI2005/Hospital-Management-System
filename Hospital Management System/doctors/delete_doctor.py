import tkinter as tk
from tkinter import messagebox

from database import fetch_one
from database import execute_query


class DeleteDoctorPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Delete Doctor",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=20)

        tk.Label(
            search_frame,
            text="Doctor ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.doctor_id = tk.Entry(
            search_frame,
            width=25
        )
        self.doctor_id.grid(row=0, column=1, padx=10)

        tk.Button(
            search_frame,
            text="Delete",
            bg="red",
            fg="white",
            width=15,
            command=self.delete_doctor
        ).grid(row=0, column=2, padx=10)

    def delete_doctor(self):

        doctor = fetch_one(
            """
            SELECT *
            FROM doctors
            WHERE doctor_id = ?
            """,
            (self.doctor_id.get(),)
        )

        if not doctor:

            messagebox.showerror(
                "Error",
                "Doctor Not Found."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete Dr. {doctor['name']}?"
        )

        if not confirm:
            return

        query = """
        DELETE FROM doctors
        WHERE doctor_id = ?
        """

        if execute_query(
            query,
            (self.doctor_id.get(),)
        ):

            messagebox.showinfo(
                "Success",
                "Doctor Deleted Successfully."
            )

            self.doctor_id.delete(0, tk.END)

        else:

            messagebox.showerror(
                "Error",
                "Unable to Delete Doctor."
            )   