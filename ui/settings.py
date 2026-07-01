import customtkinter as ctk
import json
import os


class Settings:

    FILE = "database/settings.json"

    def __init__(self, parent):

        self.frame = ctk.CTkFrame(parent)
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Settings",
            font=("Segoe UI", 28, "bold")
        ).pack(pady=20)

        self.theme = ctk.StringVar(value="Dark")

        if os.path.exists(self.FILE):
            with open(self.FILE, "r") as f:
                data = json.load(f)
                self.theme.set(data.get("theme", "Dark"))

        ctk.CTkLabel(
            self.frame,
            text="Theme"
        ).pack(pady=(20, 5))

        ctk.CTkOptionMenu(
            self.frame,
            values=["Dark", "Light"],
            variable=self.theme
        ).pack()

        ctk.CTkButton(
            self.frame,
            text="Save Settings",
            command=self.save_settings
        ).pack(pady=30)

    def save_settings(self):

        os.makedirs("database", exist_ok=True)

        with open(self.FILE, "w") as f:
            json.dump({
                "theme": self.theme.get()
            }, f, indent=4)

        if self.theme.get() == "Dark":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

        ctk.CTkInputDialog(
            text="Settings Saved!",
            title="Success"
        )