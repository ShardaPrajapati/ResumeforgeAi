import customtkinter as ctk
from ui.services.storage import StorageService
from ui.services.pdf_generator import PDFGenerator
from ui.templates import Templates


class OpenResume:

    def __init__(self, parent):

        self.frame = ctk.CTkScrollableFrame(parent)
        self.frame.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            self.frame,
            text="Saved Resumes",
            font=("Segoe UI", 28, "bold")
        ).pack(pady=20)

        resumes = StorageService.load_all()

        if len(resumes) == 0:
            ctk.CTkLabel(
                self.frame,
                text="No resumes found."
            ).pack(pady=30)
            return

        for resume in resumes:

            card = ctk.CTkFrame(self.frame)
            card.pack(fill="x", padx=15, pady=10)

            ctk.CTkLabel(
                card,
                text=resume.get("name", "Unknown"),
                font=("Segoe UI", 20, "bold")
            ).pack(anchor="w", padx=20, pady=(15, 5))

            ctk.CTkLabel(
                card,
                text=resume.get("email", "")
            ).pack(anchor="w", padx=20)

            ctk.CTkLabel(
                card,
                text=resume.get("updated_at", "")
            ).pack(anchor="w", padx=20)

            ctk.CTkButton(
                card,
                text="📄 Export PDF",
                command=lambda r=resume: self.export_pdf(r)
            ).pack(anchor="e", padx=20, pady=15)

    def export_pdf(self, resume):

        filename = PDFGenerator.export(resume)

        ctk.CTkInputDialog(
            text=f"PDF Saved Successfully!\n\n{filename}",
            title="Success"
        )