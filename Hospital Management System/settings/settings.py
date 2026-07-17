import tkinter as tk
from tkinter import messagebox

from settings.change_password import ChangePasswordPage
from settings.about import AboutPage
from settings.system_info import SystemInfoPage


class SettingsPage:

    def __init__(self, parent, user, logout_callback):

        self.parent = parent
        self.user = user
        self.logout_callback = logout_callback

        self.frame = tk.Frame(
            parent,
            bg="#ecf0f1"
        )
        self.frame.pack(fill="both", expand=True)

        # ==========================
        # TITLE
        # ==========================

        tk.Label(
            self.frame,
            text="Settings",
            font=("Arial", 28, "bold"),
            fg="#003366",
            bg="#ecf0f1"
        ).pack(pady=20)

        # ==========================
        # PROFILE FRAME
        # ==========================

        profile = tk.Frame(
            self.frame,
            bg="white",
            bd=2,
            relief="groove"
        )

        profile.pack(
            pady=20,
            padx=30,
            fill="x"
        )

        tk.Label(
            profile,
            text="User Information",
            font=("Arial",18,"bold"),
            fg="#003366",
            bg="white"
        ).pack(pady=15)

        tk.Label(
            profile,
            text=f"Full Name : {self.user['full_name']}",
            bg="white",
            anchor="w",
            font=("Arial",12)
        ).pack(fill="x", padx=20, pady=5)

        tk.Label(
            profile,
            text=f"Username : {self.user['username']}",
            bg="white",
            anchor="w",
            font=("Arial",12)
        ).pack(fill="x", padx=20, pady=5)

        tk.Label(
            profile,
            text=f"Role : {self.user['role']}",
            bg="white",
            anchor="w",
            font=("Arial",12)
        ).pack(fill="x", padx=20, pady=5)

        # ==========================
        # BUTTONS
        # ==========================

        button_frame = tk.Frame(
            self.frame,
            bg="#ecf0f1"
        )

        button_frame.pack(pady=35)

        tk.Button(
            button_frame,
            text="Change Password",
            width=24,
            height=2,
            bg="#3498db",
            fg="white",
            font=("Arial",11,"bold"),
            cursor="hand2",
            command=self.change_password
        ).grid(row=0,column=0,padx=15,pady=10)

        tk.Button(
            button_frame,
            text="System Information",
            width=24,
            height=2,
            bg="#27ae60",
            fg="white",
            font=("Arial",11,"bold"),
            cursor="hand2",
            command=self.system_info
        ).grid(row=0,column=1,padx=15,pady=10)

        tk.Button(
            button_frame,
            text="About Software",
            width=24,
            height=2,
            bg="#8e44ad",
            fg="white",
            font=("Arial",11,"bold"),
            cursor="hand2",
            command=self.about
        ).grid(row=1,column=0,padx=15,pady=10)

        tk.Button(
            button_frame,
            text="Logout",
            width=24,
            height=2,
            bg="#e74c3c",
            fg="white",
            font=("Arial",11,"bold"),
            cursor="hand2",
            command=self.logout
        ).grid(row=1,column=1,padx=15,pady=10)

    # =================================

    def clear_parent(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

    # =================================

    def change_password(self):

        self.clear_parent()

        ChangePasswordPage(
            self.parent,
            self.user,
            self.logout_callback
        )

    # =================================

    def about(self):

        self.clear_parent()

        AboutPage(
            self.parent,
            self.user,
            self.logout_callback
        )

    # =================================

    def system_info(self):

        self.clear_parent()

        SystemInfoPage(
            self.parent,
            self.user,
            self.logout_callback
        )

    # =================================

    def logout(self):
        self.logout_callback()