import tkinter as tk
from tkinter import messagebox

from database import fetch_one
from database import execute_query


class DeleteAppointmentPage:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Delete Appointment",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#003366"
        ).pack(pady=20)

        search_frame = tk.Frame(self.frame, bg="white")
        search_frame.pack(pady=20)

        tk.Label(
            search_frame,
            text="Appointment ID",
            bg="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10)

        self.appointment_id = tk.Entry(
            search_frame,
            width=25
        )
        self.appointment_id.grid(row=0, column=1, padx=10)

        tk.Button(
            search_frame,
            text="Delete",
            bg="red",
            fg="white",
            width=15,
            command=self.delete_appointment
        ).grid(row=0, column=2, padx=10)

    def delete_appointment(self):

        appointment = fetch_one(
            """
            SELECT *
            FROM appointments
            WHERE appointment_id = ?
            """,
            (self.appointment_id.get(),)
        )

        if not appointment:

            messagebox.showerror(
                "Error",
                "Appointment Not Found."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete Appointment ID {appointment['appointment_id']}?"
        )

        if not confirm:
            return

        query = """
        DELETE FROM appointments
        WHERE appointment_id = ?
        """

        if execute_query(
            query,
            (self.appointment_id.get(),)
        ):

            messagebox.showinfo(
                "Success",
                "Appointment Deleted Successfully."
            )

            self.appointment_id.delete(0, tk.END)

        else:

            messagebox.showerror(
                "Error",
                "Unable To Delete Appointment."
            )