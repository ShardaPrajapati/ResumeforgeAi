from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os


class PDFGenerator:

    @staticmethod
    def export(resume):

        os.makedirs("exports", exist_ok=True)

        filename = f"exports/{resume['name'].replace(' ','_')}_Resume.pdf"

        pdf = canvas.Canvas(filename, pagesize=A4)

        y = 800

        pdf.setFont("Helvetica-Bold", 22)
        pdf.drawString(50, y, resume["name"])

        y -= 30
        pdf.setFont("Helvetica", 12)

        pdf.drawString(50, y, resume["email"])
        y -= 20

        pdf.drawString(50, y, resume["phone"])
        y -= 20

        pdf.drawString(50, y, resume["address"])

        sections = [
            ("Education", resume["education"]),
            ("Experience", resume["experience"]),
            ("Skills", resume["skills"]),
            ("Projects", resume["projects"]),
            ("Certifications", resume["certifications"]),
            ("Languages", resume["languages"])
        ]

        for title, content in sections:

            y -= 35

            pdf.setFont("Helvetica-Bold", 15)
            pdf.drawString(50, y, title)

            y -= 20

            pdf.setFont("Helvetica", 11)

            for line in content.split("\n"):
                pdf.drawString(60, y, line)
                y -= 15

        pdf.save()

        return filename