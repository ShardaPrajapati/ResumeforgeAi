import customtkinter as ctk
from ui.dashboard import Dashboard

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("ResumeForge AI")
app.geometry("1200x700")

Dashboard(app)

app.mainloop()