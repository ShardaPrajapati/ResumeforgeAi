import customtkinter as ctk
import json
import os


class Templates:

    FILE = "database/template.json"

    def __init__(self, parent):

        self.frame = ctk.CTkScrollableFrame(parent)
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Resume Templates",
            font=("Segoe UI", 28, "bold")
        ).pack(pady=20)

        templates = [
            "Modern",
            "Professional",
            "Minimal",
            "Corporate",
            "Creative"
        ]

        for template in templates:

            card = ctk.CTkFrame(self.frame)
            card.pack(fill="x", pady=10)

            ctk.CTkLabel(
                card,
                text=template,
                font=("Segoe UI", 20, "bold")
            ).pack(side="left", padx=20, pady=20)

            ctk.CTkButton(
                card,
                text="Use Template",
                command=lambda t=template: self.select_template(t)
            ).pack(side="right", padx=20)

    def select_template(self, template):

        os.makedirs("database", exist_ok=True)

        with open(self.FILE, "w") as file:
            json.dump({"template": template}, file, indent=4)

        dialog = ctk.CTkInputDialog(
            text=f"{template} template selected!",
            title="Template"
        )