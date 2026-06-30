# PA Form Automator

AI-powered system that automates insurance Prior Authorization (PA) form filling for medical clinics — extracting patient data from referral/chart PDFs and auto-filling insurer PA forms.

## Problem

Clinic staff manually copy patient data (diagnosis, ICD-10/CPT codes, physician info, medication) from chart PDFs into insurer-specific PA forms, one field at a time. This takes 20-30 minutes per patient and clinics process 20-80+ PA requests per week.

## What it does

1. Upload a patient chart/referral PDF
2. Upload a blank insurer PA form PDF (any insurer's layout)
3. System extracts structured patient data via LLM (Groq/Llama 3.3)
4. System auto-matches extracted data to the form's fillable fields using fuzzy matching
5. Returns a filled, downloadable PDF, with low-confidence fields flagged for human review

## Tech Stack

- Backend: FastAPI (Python)
- AI: Groq API (Llama 3.3 70B) for structured field extraction
- PDF processing: pdfplumber, pytesseract (OCR fallback), pypdf (form filling)
- Frontend: Vanilla HTML/JS

## Results

Tested across two structurally different insurer form layouts:
- Form A (matching field names): 9/9 fields auto-filled, 0 needing review
- Form B (different naming convention): 7/9 fields auto-filled correctly, 2 flagged for human review

## Setup

git clone REPO_URL
cd pa-automation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
brew install tesseract poppler

export GROQ_API_KEY=your_key_here

cd app
uvicorn main:app --reload --port 8000

Open 127.0.0.1:8000 in your browser.

## Architecture

chart.pdf and pa_form.pdf are uploaded.
extract_text.py pulls text via pdfplumber with OCR fallback.
extract_fields.py sends text to Groq LLM and returns structured JSON.
fill_form.py fuzzy-matches JSON keys to PDF form field names and fills the PDF.
Output: pa_form_filled.pdf

## Project Structure

app/main.py - FastAPI backend
app/extract_text.py - PDF text extraction with OCR fallback
app/extract_fields.py - LLM-based structured extraction
app/fill_form.py - Fuzzy field matching and PDF filling
app/static/index.html - Frontend
tests/sample_data/ - Test chart and two different insurer form layouts
requirements.txt - Python dependencies

## Future Improvements

- Procore/EHR API integration for direct chart pulling
- Fine-tuned smaller model to reduce per-document inference cost
- Confidence scoring per field with explicit thresholds for auto-approval
- Multi-page/multi-form batch processing
