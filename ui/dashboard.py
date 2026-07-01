import customtkinter as ctk
from ui.home import HomePage
from ui.resume_form import ResumeForm
from ui.open_resume import OpenResume
from ui.templates import Templates
from ui.settings import Settings


class Dashboard:

    def __init__(self, root):

        self.root = root

        self.sidebar = ctk.CTkFrame(root, width=220, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(
            self.sidebar,
            text="ResumeForge AI",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=25)

        ctk.CTkButton(
            self.sidebar,
            text="🏠 Home",
            command=self.show_home
        ).pack(fill="x", padx=15, pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="📄 New Resume",
            command=self.show_resume
        ).pack(fill="x", padx=15, pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="📂 Open Resume",
            command=self.show_open_resume
        ).pack(fill="x", padx=15, pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="🎨 Templates",
            command=self.show_templates
        ).pack(fill="x", padx=15, pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="📊 ATS Checker"
        ).pack(fill="x", padx=15, pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="⚙ Settings",
            command=self.show_settings
        ).pack(fill="x", padx=15, pady=8)

        self.main = ctk.CTkFrame(root)
        self.main.pack(side="left", fill="both", expand=True)

        self.show_home()

    def clear_main(self):
        for widget in self.main.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_main()
        HomePage(self.main)

    def show_resume(self):
        self.clear_main()
        ResumeForm(self.main)

    def show_open_resume(self):
        self.clear_main()
        OpenResume(self.main)

    def show_templates(self):
        self.clear_main()
        Templates(self.main)

    def show_settings(self):
        self.clear_main()
        Settings(self.main)