import pdfplumber
import pytesseract
from pdf2image import convert_from_path

def extract_text(file_path: str) -> str:
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    if len(text.strip()) < 30:
        text = ""
        images = convert_from_path(file_path)
        for img in images:
            text += pytesseract.image_to_string(img) + "\n"

    return text.strip()


if __name__ == "__main__":
    import sys
    result = extract_text(sys.argv[1])
    print(result)
