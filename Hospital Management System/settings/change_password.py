import tkinter as tk
from tkinter import messagebox

from database import fetch_one, execute_query
from database import (
    verify_user_password,
    update_user_password,
    get_user
)


class ChangePasswordPage:

    def __init__(self, parent, user, logout_callback):

        self.parent = parent
        self.user = user
        self.logout_callback = logout_callback

        self.frame = tk.Frame(parent, bg="#ecf0f1")
        self.frame.pack(fill="both", expand=True)

        # ==========================
        # TITLE
        # ==========================

        tk.Label(
            self.frame,
            text="Change Password",
            font=("Arial", 28, "bold"),
            fg="#003366",
            bg="#ecf0f1"
        ).pack(pady=20)

        # ==========================
        # FORM
        # ==========================

        form = tk.Frame(
            self.frame,
            bg="white",
            bd=2,
            relief="groove"
        )

        form.pack(pady=30)

        # Current Password

        tk.Label(
            form,
            text="Current Password",
            bg="white",
            font=("Arial",12)
        ).grid(row=0,column=0,padx=20,pady=15,sticky="w")

        self.current_password = tk.Entry(
            form,
            width=35,
            show="*",
            font=("Arial",11)
        )

        self.current_password.grid(row=0,column=1,padx=20)

        # New Password

        tk.Label(
            form,
            text="New Password",
            bg="white",
            font=("Arial",12)
        ).grid(row=1,column=0,padx=20,pady=15,sticky="w")

        self.new_password = tk.Entry(
            form,
            width=35,
            show="*",
            font=("Arial",11)
        )

        self.new_password.grid(row=1,column=1,padx=20)

        # Confirm Password

        tk.Label(
            form,
            text="Confirm Password",
            bg="white",
            font=("Arial",12)
        ).grid(row=2,column=0,padx=20,pady=15,sticky="w")

        self.confirm_password = tk.Entry(
            form,
            width=35,
            show="*",
            font=("Arial",11)
        )

        self.confirm_password.grid(row=2,column=1,padx=20)

        # ==========================
        # BUTTONS
        # ==========================

        button_frame = tk.Frame(
            self.frame,
            bg="#ecf0f1"
        )

        button_frame.pack(pady=20)

        tk.Button(
            button_frame,
            text="Save Password",
            width=18,
            bg="#27ae60",
            fg="white",
            font=("Arial",11,"bold"),
            command=self.save_password
        ).grid(row=0,column=0,padx=10)

        tk.Button(
            button_frame,
            text="Clear",
            width=18,
            bg="#e67e22",
            fg="white",
            font=("Arial",11,"bold"),
            command=self.clear_fields
        ).grid(row=0,column=1,padx=10)

    # =====================================

    def clear_fields(self):

        self.current_password.delete(0, tk.END)
        self.new_password.delete(0, tk.END)
        self.confirm_password.delete(0, tk.END)

    # =====================================

    def save_password(self):

        if (
            self.current_password.get()=="" or
            self.new_password.get()=="" or
            self.confirm_password.get()==""
        ):

            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )
            return

        if self.new_password.get()!=self.confirm_password.get():

            messagebox.showerror(
                "Error",
                "New Password and Confirm Password do not match."
            )
            return

        query = """
        SELECT password
        FROM users
        WHERE username=?
        """
        data = get_user(self.user["username"])

        data = fetch_one(
            query,
            (self.user["username"],)
        )

        if data is None:

            messagebox.showerror(
                "Error",
                "User not found."
            )
            return

        if not verify_user_password(
            self.user["username"],
            self.current_password.get()
        ):

            messagebox.showerror(
                "Error",
                "Current Password is incorrect."
            )
            return

        update_query = """
        UPDATE users
        SET password=?
        WHERE username=?
        """

        ok = update_user_password(
            self.user["username"],
            self.new_password.get()
        )

        if ok:

            messagebox.showinfo(
                "Success",
                "Password Changed Successfully."
            )

            self.clear_fields()

        else:

            messagebox.showerror(
                "Error",
                "Unable to change password."
            )