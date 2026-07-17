import tkinter as tk
import platform
import sqlite3
from datetime import datetime


class SystemInfoPage:

    def __init__(self, parent, user, logout_callback):

        self.parent = parent
        self.user = user
        self.logout_callback = logout_callback

        self.frame = tk.Frame(
            parent,
            bg="#ecf0f1"
        )

        self.frame.pack(fill="both", expand=True)

        # ======================================
        # TITLE
        # ======================================

        tk.Label(
            self.frame,
            text="System Information",
            font=("Arial", 28, "bold"),
            fg="#003366",
            bg="#ecf0f1"
        ).pack(pady=20)

        # ======================================
        # INFORMATION FRAME
        # ======================================

        info_frame = tk.Frame(
            self.frame,
            bg="white",
            bd=2,
            relief="groove"
        )

        info_frame.pack(
            padx=30,
            pady=20,
            fill="x"
        )

        # ======================================
        # DATABASE STATUS
        # ======================================

        try:

            connection = sqlite3.connect("database/hospital.db")
            connection.close()

            database_status = "Connected"

        except:

            database_status = "Not Connected"

        # ======================================
        # DATA
        # ======================================

        data = [

            ("Software Name", "Hospital Management System"),

            ("Version", "1.0"),

            ("Logged In User", self.user["full_name"]),

            ("Username", self.user["username"]),

            ("Role", self.user["role"]),

            ("Database", database_status),

            ("Python Version", platform.python_version()),

            ("Operating System", platform.system()),

            ("OS Release", platform.release()),

            ("Machine", platform.machine()),

            ("Processor", platform.processor()),

            ("Current Date",
             datetime.now().strftime("%d-%m-%Y")),

            ("Current Time",
             datetime.now().strftime("%I:%M:%S %p"))

        ]

        # ======================================
        # SHOW DATA
        # ======================================

        for title, value in data:

            row = tk.Frame(
                info_frame,
                bg="white"
            )

            row.pack(
                fill="x",
                padx=20,
                pady=7
            )

            tk.Label(

                row,

                text=title + " :",

                width=25,

                anchor="w",

                bg="white",

                font=("Arial",12,"bold")

            ).pack(side="left")

            tk.Label(

                row,

                text=str(value),

                bg="white",

                font=("Arial",12),

                anchor="w"

            ).pack(side="left")

        # ======================================
        # BACK BUTTON
        # ======================================

        tk.Button(

            self.frame,

            text="Back To Settings",

            width=22,

            height=2,

            bg="#3498db",

            fg="white",

            font=("Arial",11,"bold"),

            command=self.back

        ).pack(pady=25)

    # ======================================

    def back(self):

        from settings.settings import SettingsPage

        self.frame.destroy()

        SettingsPage(
            self.parent,
            self.user,
            self.logout_callback
        )