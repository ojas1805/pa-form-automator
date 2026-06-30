from reportlab.pdfgen import canvas

def make_pdf():
    c = canvas.Canvas("chart.pdf")
    text = c.beginText(50, 750)
    text.setFont("Helvetica", 11)
    lines = [
        "Patient Referral Note",
        "",
        "Patient Name: John Smith",
        "Date of Birth: 1985-03-12",
        "Diagnosis: Type 2 Diabetes Mellitus",
        "ICD-10 Code: E11.9",
        "Procedure Requested: Continuous Glucose Monitor",
        "CPT Code: 95251",
        "Referring Physician: Dr. Sarah Lee",
        "NPI: 1234567890",
        "Medication: Ozempic",
        "Dosage: 0.5mg weekly",
    ]
    for line in lines:
        text.textLine(line)
    c.drawText(text)
    c.save()

make_pdf()
