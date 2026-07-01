import customtkinter as ctk
from ui.services.storage import StorageService


class ResumeForm:

    def __init__(self, parent):

        StorageService.initialize()

        self.frame = ctk.CTkScrollableFrame(parent)
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Resume Details",
            font=("Segoe UI", 28, "bold")
        ).pack(pady=20)

        self.full_name = self.create_entry("Full Name")
        self.email = self.create_entry("Email")
        self.phone = self.create_entry("Phone")
        self.address = self.create_entry("Address")
        self.linkedin = self.create_entry("LinkedIn")
        self.github = self.create_entry("GitHub")
        self.portfolio = self.create_entry("Portfolio")

        self.education = self.create_textbox("Education")
        self.skills = self.create_textbox("Skills")
        self.experience = self.create_textbox("Experience")
        self.projects = self.create_textbox("Projects")
        self.certifications = self.create_textbox("Certifications")
        self.languages = self.create_textbox("Languages")

        ctk.CTkButton(
            self.frame,
            text="💾 Save Resume",
            command=self.save_resume,
            height=45
        ).pack(pady=20)

    def create_entry(self, label):

        ctk.CTkLabel(self.frame, text=label).pack(anchor="w", pady=(10,0))

        entry = ctk.CTkEntry(self.frame, height=40)
        entry.pack(fill="x", pady=5)

        return entry

    def create_textbox(self, label):

        ctk.CTkLabel(self.frame, text=label).pack(anchor="w", pady=(10,0))

        textbox = ctk.CTkTextbox(self.frame, height=120)
        textbox.pack(fill="x", pady=5)

        return textbox

    def save_resume(self):

        data = {
            "name": self.full_name.get(),
            "email": self.email.get(),
            "phone": self.phone.get(),
            "address": self.address.get(),
            "linkedin": self.linkedin.get(),
            "github": self.github.get(),
            "portfolio": self.portfolio.get(),
            "education": self.education.get("1.0", "end").strip(),
            "skills": self.skills.get("1.0", "end").strip(),
            "experience": self.experience.get("1.0", "end").strip(),
            "projects": self.projects.get("1.0", "end").strip(),
            "certifications": self.certifications.get("1.0", "end").strip(),
            "languages": self.languages.get("1.0", "end").strip()
        }
        ctk.CTkButton(
    self.frame,
    text="💾 Save Resume",
    command=self.save_resume,
    height=45
).pack(pady=20)

        StorageService.save_resume(data)

        ctk.CTkInputDialog(
            text="Resume Saved Successfully!",
            title="Success"
        )