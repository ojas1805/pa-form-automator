from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

c = canvas.Canvas("pa_form.pdf", pagesize=letter)
form = c.acroForm

c.setFont("Helvetica", 10)

fields = [
    ("patient_full_name", "Patient Full Name:", 700),
    ("date_of_birth", "Date of Birth:", 670),
    ("diagnosis_description", "Diagnosis:", 640),
    ("icd10", "ICD-10 Code:", 610),
    ("cpt_code", "CPT Code:", 580),
    ("physician_full_name", "Physician Name:", 550),
    ("npi_number", "NPI Number:", 520),
    ("medication_name", "Medication:", 490),
    ("dosage_info", "Dosage:", 460),
]

for name, label, y in fields:
    c.drawString(50, y, label)
    form.textfield(
        name=name,
        tooltip=name,
        x=220, y=y - 5,
        width=250, height=20,
        borderStyle="inset",
        forceBorder=True,
    )

c.save()
print("pa_form.pdf created")
