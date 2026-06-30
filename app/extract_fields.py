import os
import json
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

SCHEMA_PROMPT = """Extract the following fields from this medical chart text.
Return ONLY valid JSON, no markdown, no explanation.

Fields:
- patient_name
- dob (format YYYY-MM-DD, or null)
- diagnosis
- icd10_code
- cpt_code
- physician_name
- npi
- medication
- dosage

If a field is not found, set it to null.

Chart text:
---
{text}
---
"""

def extract_fields(text: str) -> dict:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=1000,
        messages=[
            {"role": "user", "content": SCHEMA_PROMPT.format(text=text)}
        ]
    )
    raw = response.choices[0].message.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)


if __name__ == "__main__":
    from extract_text import extract_text
    import sys
    text = extract_text(sys.argv[1])
    fields = extract_fields(text)
    print(json.dumps(fields, indent=2))
