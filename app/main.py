from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import shutil, os, uuid, traceback

from extract_text import extract_text
from extract_fields import extract_fields
from fill_form import fill_pdf

app = FastAPI(title="PA Form Automator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

MAX_FILE_SIZE_MB = 15

def validate_pdf(file: UploadFile):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail=f"{file.filename} is not a PDF file")

@app.post("/process")
async def process(chart: UploadFile = File(...), form: UploadFile = File(...)):
    validate_pdf(chart)
    validate_pdf(form)

    job_id = str(uuid.uuid4())[:8]
    chart_path = f"uploads/{job_id}_chart.pdf"
    form_path = f"uploads/{job_id}_form.pdf"
    output_path = f"outputs/{job_id}_filled.pdf"

    try:
        with open(chart_path, "wb") as f:
            content = await chart.read()
            if len(content) > MAX_FILE_SIZE_MB * 1024 * 1024:
                raise HTTPException(status_code=400, detail="Chart PDF exceeds 15MB limit")
            f.write(content)

        with open(form_path, "wb") as f:
            content = await form.read()
            if len(content) > MAX_FILE_SIZE_MB * 1024 * 1024:
                raise HTTPException(status_code=400, detail="Form PDF exceeds 15MB limit")
            f.write(content)

        text = extract_text(chart_path)
        if not text or len(text.strip()) < 10:
            raise HTTPException(status_code=422, detail="Could not extract readable text from chart PDF")

        data = extract_fields(text)

        form_fields_check = fill_pdf.__module__  # noop, just ensures import worked
        filled, unmatched = fill_pdf(form_path, data, output_path)

        if not filled:
            raise HTTPException(status_code=422, detail="No fillable form fields found in the insurer form PDF")

        return {
            "job_id": job_id,
            "extracted_data": data,
            "filled_fields": filled,
            "unmatched_fields": unmatched,
            "fields_filled_count": len(filled),
            "fields_unmatched_count": len(unmatched),
            "download_url": f"/download/{job_id}",
        }

    except HTTPException:
        raise
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")
    finally:
        for p in [chart_path, form_path]:
            if os.path.exists(p):
                os.remove(p)

@app.get("/download/{job_id}")
async def download(job_id: str):
    path = f"outputs/{job_id}_filled.pdf"
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="File not found or already expired")
    return FileResponse(path, filename="filled_pa_form.pdf", media_type="application/pdf")

@app.get("/health")
async def health():
    return {"status": "ok"}

app.mount("/", StaticFiles(directory="static", html=True), name="static")
