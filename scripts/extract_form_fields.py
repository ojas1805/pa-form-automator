from pypdf import PdfReader

def get_form_fields(pdf_path: str) -> list:
    reader = PdfReader(pdf_path)
    fields = reader.get_fields()
    if not fields:
        return []
    return list(fields.keys())


if __name__ == "__main__":
    import sys
    field_names = get_form_fields(sys.argv[1])
    for f in field_names:
        print(f)
