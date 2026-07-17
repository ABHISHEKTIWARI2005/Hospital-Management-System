from dashboard.dashboard import Dashboard
from database import fetch_one
import tkinter as tk
from tkinter import ttk, messagebox




class LoginWindow:

    def __init__(self, root):

        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        title = tk.Label(
            self.root,
            text="Hospital Management System",
            font=("Arial", 22, "bold"),
            fg="darkblue"
        )
        title.pack(pady=20)

        subtitle = tk.Label(
            self.root,
            text="Login",
            font=("Arial", 16)
        )
        subtitle.pack(pady=10)

        form = tk.Frame(self.root)
        form.pack(pady=20)

        tk.Label(form, text="Username", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.username = tk.Entry(form, width=35)
        self.username.grid(row=0, column=1)

        tk.Label(form, text="Password", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.password = tk.Entry(form, show="*", width=35)
        self.password.grid(row=1, column=1)

        tk.Label(form, text="Role", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10, sticky="w")

        self.role = ttk.Combobox(
            form,
            values=["Admin", "Doctor", "Receptionist"],
            state="readonly",
            width=32
        )

        self.role.current(0)
        self.role.grid(row=2, column=1)

        login_btn = tk.Button(
            self.root,
            text="Login",
            bg="green",
            fg="white",
            font=("Arial", 12, "bold"),
            width=20,
            command=self.login
        )

        login_btn.pack(pady=20)

    def login(self):

        username = self.username.get().strip()
        password = self.password.get().strip()
        role = self.role.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "Please fill all fields.")
            return

        query = """
        SELECT * FROM users
        WHERE username = ?
        AND password = ?
        AND role = ?
        """

        user = fetch_one(query, (username, password, role))

        if user:
            messagebox.showinfo(
                "Success",
                f"Welcome {user['full_name']}"
            )

            for widget in self.root.winfo_children():
                widget.destroy()

            

            Dashboard(self.root, user)

            

            

            # Dashboard yahan baad me open karenge

        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )
        


if __name__ == "__main__":

    root = tk.Tk()

    app = LoginWindow(root)

    root.mainloop()