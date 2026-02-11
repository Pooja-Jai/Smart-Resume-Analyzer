from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from utils import extract_text_from_pdf
from skills import analyze_skill_gap

app = FastAPI(title="Smart Resume Analyzer")

# ✅ ADD THIS CORS CONFIG
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allows frontend (Live Server)
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze-resume")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_role: str = Form(...)
):
    resume_text = extract_text_from_pdf(resume.file)

    analysis = analyze_skill_gap(resume_text, job_role)

    return {
        "message": "Resume analyzed successfully",
        "analysis": analysis
    }
