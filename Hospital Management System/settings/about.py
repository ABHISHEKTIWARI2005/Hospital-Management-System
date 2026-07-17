import tkinter as tk


class AboutPage:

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
            text="About Software",
            font=("Arial", 28, "bold"),
            fg="#003366",
            bg="#ecf0f1"
        ).pack(pady=20)

        # ==========================
        # INFORMATION FRAME
        # ==========================

        info = tk.Frame(
            self.frame,
            bg="white",
            bd=2,
            relief="groove"
        )

        info.pack(
            padx=30,
            pady=20,
            fill="x"
        )

        data = [

            ("Software Name", "Hospital Management System"),

            ("Version", "1.0"),

            ("Programming Language", "Python 3"),

            ("GUI", "Tkinter"),

            ("Database", "SQLite"),

            ("Developer", "Abhishek Tiwari"),

            ("Project Type", "Final Year Project"),

            ("Department", "Computer Science & Engineering")

        ]

        for title, value in data:

            row = tk.Frame(
                info,
                bg="white"
            )

            row.pack(
                fill="x",
                padx=20,
                pady=8
            )

            tk.Label(
                row,
                text=title + " :",
                width=25,
                anchor="w",
                bg="white",
                font=("Arial", 12, "bold")
            ).pack(side="left")

            tk.Label(
                row,
                text=value,
                bg="white",
                anchor="w",
                font=("Arial", 12)
            ).pack(side="left")

        # ==========================
        # DESCRIPTION
        # ==========================

        tk.Label(
            self.frame,
            text=(
                "Hospital Management System is developed using "
                "Python Tkinter and SQLite Database.\n"
                "This software manages Patients, Doctors, "
                "Appointments, Billing and Reports."
            ),
            bg="#ecf0f1",
            justify="center",
            font=("Arial", 12)
        ).pack(pady=30)

        # ==========================
        # BACK BUTTON
        # ==========================

        tk.Button(
            self.frame,
            text="Back to Settings",
            bg="#3498db",
            fg="white",
            width=20,
            height=2,
            font=("Arial", 11, "bold"),
            command=self.back
        ).pack(pady=20)

    # ==========================

    def back(self):

        from settings.settings import SettingsPage

        self.frame.destroy()

        SettingsPage(
            self.parent,
            self.user,
            self.logout_callback
        )