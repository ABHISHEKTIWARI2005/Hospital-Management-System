from database.database import execute_query
import sqlite3

import tkinter as tk
from tkinter import ttk, messagebox


class RegisterWindow:

    def __init__(self, root):

        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("700x650")
        self.root.resizable(False, False)

        # =======================
        # Heading
        # =======================

        title = tk.Label(
            self.root,
            text="Hospital Management System",
            font=("Arial", 22, "bold"),
            fg="darkblue"
        )
        title.pack(pady=20)

        subtitle = tk.Label(
            self.root,
            text="Create New Account",
            font=("Arial", 16)
        )
        subtitle.pack(pady=10)

        # =======================
        # Form
        # =======================

        form = tk.Frame(self.root)
        form.pack(pady=20)

        tk.Label(form, text="Full Name", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.full_name = tk.Entry(form, width=35)
        self.full_name.grid(row=0, column=1)

        tk.Label(form, text="Username", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.username = tk.Entry(form, width=35)
        self.username.grid(row=1, column=1)

        tk.Label(form, text="Email", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.email = tk.Entry(form, width=35)
        self.email.grid(row=2, column=1)

        tk.Label(form, text="Mobile Number", font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10, sticky="w")
        self.mobile = tk.Entry(form, width=35)
        self.mobile.grid(row=3, column=1)

        tk.Label(form, text="Password", font=("Arial", 12)).grid(row=4, column=0, padx=10, pady=10, sticky="w")
        self.password = tk.Entry(form, show="*", width=35)
        self.password.grid(row=4, column=1)

        tk.Label(form, text="Confirm Password", font=("Arial", 12)).grid(row=5, column=0, padx=10, pady=10, sticky="w")
        self.confirm = tk.Entry(form, show="*", width=35)
        self.confirm.grid(row=5, column=1)

        tk.Label(form, text="Role", font=("Arial", 12)).grid(row=6, column=0, padx=10, pady=10, sticky="w")

        self.role = ttk.Combobox(
            form,
            values=["Admin", "Doctor", "Receptionist"],
            state="readonly",
            width=32
        )
        self.role.current(0)
        self.role.grid(row=6, column=1)

        register_btn = tk.Button(
            self.root,
            text="Register",
            width=20,
            bg="green",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.register
        )

        register_btn.pack(pady=20)

        login = tk.Label(
            self.root,
            text="Already have an account? Login",
            fg="blue",
            cursor="hand2",
            font=("Arial", 11)
        )

        login.pack()

    def register(self):

        full_name = self.full_name.get()
        username = self.username.get()
        email = self.email.get()
        mobile = self.mobile.get()
        password = self.password.get()
        confirm = self.confirm.get()
        role = self.role.get()

        if full_name == "" or username == "" or email == "" or mobile == "" or password == "" or confirm == "":
            messagebox.showerror("Error", "All Fields are Required")
            return

        if password != confirm:
            messagebox.showerror("Error", "Passwords Do Not Match")
            return

        query = """
        INSERT INTO users
        (full_name, username, email, mobile, password, role)
        VALUES (?, ?, ?, ?, ?, ?)
        """

        values = (
            full_name,
            username,
            email,
            mobile,
            password,
            role
        )

        success = execute_query(query, values)

        if success:
            messagebox.showinfo("Success", "Registration Successful")

            self.full_name.delete(0, tk.END)
            self.username.delete(0, tk.END)
            self.email.delete(0, tk.END)
            self.mobile.delete(0, tk.END)
            self.password.delete(0, tk.END)
            self.confirm.delete(0, tk.END)

        else:
            messagebox.showerror("Error", "Registration Failed")


if __name__ == "__main__":

    root = tk.Tk()

    app = RegisterWindow(root)

    root.mainloop()