from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

c = canvas.Canvas("pa_form_2.pdf", pagesize=letter)
form = c.acroForm
c.setFont("Helvetica", 10)

# Different field names, different order, different labels
fields = [
    ("full_name_of_patient", "Full Name of Patient:", 720),
    ("birth_date", "Birth Date:", 690),
    ("primary_dx", "Primary Diagnosis:", 660),
    ("dx_code", "Diagnosis Code (ICD-10):", 630),
    ("procedure_code", "Procedure Code (CPT):", 600),
    ("requesting_provider", "Requesting Provider:", 570),
    ("provider_npi_num", "Provider NPI #:", 540),
    ("drug_name", "Drug/Medication Requested:", 510),
    ("dose_freq", "Dose & Frequency:", 480),
]

for name, label, y in fields:
    c.drawString(50, y, label)
    form.textfield(
        name=name, tooltip=name,
        x=280, y=y - 5, width=250, height=20,
        borderStyle="inset", forceBorder=True,
    )

c.save()
print("pa_form_2.pdf created")
