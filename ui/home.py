import customtkinter as ctk


class HomePage:

    def __init__(self, parent):

        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            self.frame,
            text="ResumeForge AI",
            font=("Segoe UI", 36, "bold")
        )
        title.pack(pady=(60, 10))

        subtitle = ctk.CTkLabel(
            self.frame,
            text="Professional AI Resume Builder",
            font=("Segoe UI", 18)
        )
        subtitle.pack(pady=(0, 40))

        stats = ctk.CTkFrame(self.frame)
        stats.pack(pady=20)

        self.card(stats, "📄", "Resumes", "0").grid(row=0, column=0, padx=15)
        self.card(stats, "⭐", "ATS Score", "--").grid(row=0, column=1, padx=15)
        self.card(stats, "📥", "Exports", "0").grid(row=0, column=2, padx=15)

        recent = ctk.CTkFrame(self.frame)
        recent.pack(fill="x", padx=50, pady=40)

        ctk.CTkLabel(
            recent,
            text="Recent Activity",
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 10))

        ctk.CTkLabel(
            recent,
            text="No resumes created yet.",
            font=("Segoe UI", 15)
        ).pack(anchor="w", padx=20, pady=(0, 20))

    def card(self, parent, icon, title, value):

        frame = ctk.CTkFrame(parent, width=180, height=130)
        frame.grid_propagate(False)

        ctk.CTkLabel(
            frame,
            text=icon,
            font=("Segoe UI Emoji", 32)
        ).pack(pady=(15, 5))

        ctk.CTkLabel(
            frame,
            text=value,
            font=("Segoe UI", 28, "bold")
        ).pack()

        ctk.CTkLabel(
            frame,
            text=title,
            font=("Segoe UI", 15)
        ).pack(pady=(5, 10))

        return frame