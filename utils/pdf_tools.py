
import os
import datetime
from fpdf import FPDF

def save_analysis_to_pdf(image_name, analysis_text, output_path="outputs/report.pdf"):
    os.makedirs("outputs", exist_ok=True)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Medical Imaging Report", ln=True, align="C")
    pdf.ln(10)
    pdf.cell(200, 10, txt=f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=True)
    pdf.cell(200, 10, txt=f"Image: {image_name}", ln=True)
    pdf.ln(10)
    pdf.multi_cell(0, 10, txt=analysis_text)
    pdf.output(output_path)
    return output_path
