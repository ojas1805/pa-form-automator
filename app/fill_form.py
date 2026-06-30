from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject
from difflib import SequenceMatcher

FIELD_MAP_HINTS = {
    "patient_full_name": "patient_name",
    "date_of_birth": "dob",
    "diagnosis_description": "diagnosis",
    "icd10": "icd10_code",
    "cpt_code": "cpt_code",
    "physician_full_name": "physician_name",
    "npi_number": "npi",
    "medication_name": "medication",
    "dosage_info": "dosage",
}

def best_match(form_field, data_keys):
    if form_field in FIELD_MAP_HINTS and FIELD_MAP_HINTS[form_field] in data_keys:
        return FIELD_MAP_HINTS[form_field]
    scores = [(k, SequenceMatcher(None, form_field, k).ratio()) for k in data_keys]
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[0][0] if scores and scores[0][1] > 0.4 else None

def fill_pdf(template_path, data, output_path):
    reader = PdfReader(template_path)
    writer = PdfWriter()
    writer.append(reader)
    form_fields = reader.get_fields()
    field_names = list(form_fields.keys()) if form_fields else []
    fill_values = {}
    unmatched = []
    for field in field_names:
        match_key = best_match(field, list(data.keys()))
        if match_key and data.get(match_key):
            fill_values[field] = str(data[match_key])
        else:
            unmatched.append(field)
    for page in writer.pages:
        writer.update_page_form_field_values(page, fill_values)

    if "/AcroForm" in writer._root_object:
        writer._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)

    with open(output_path, "wb") as f:
        writer.write(f)
    return fill_values, unmatched

if __name__ == "__main__":
    import sys, json
    from extract_text import extract_text
    from extract_fields import extract_fields
    chart_path = sys.argv[1]
    form_path = sys.argv[2]
    text = extract_text(chart_path)
    data = extract_fields(text)
    print("Extracted data:", json.dumps(data, indent=2))
    filled, unmatched = fill_pdf(form_path, data, "pa_form_filled.pdf")
    print("Filled fields:", json.dumps(filled, indent=2))
    print("Unmatched/needs review:", unmatched)
    print("Output saved to pa_form_filled.pdf")
