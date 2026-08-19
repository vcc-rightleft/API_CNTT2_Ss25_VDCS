from fastapi import FastAPI, Form, File, UploadFile
from typing import Optional
from datetime import datetime
import validators
import storage
from database import student_attempts_db

app = FastAPI()

@app.post("/api/v1/submissions")
async def submit_assignment(
    student_id: str = Form(...), student_name: str = Form(...),
    assignment_id: int = Form(...), note: Optional[str] = Form(None),
    submission_file: UploadFile = File(...)
):
    student_id, student_name = validators.validate_student(student_id, student_name)
    assign = validators.validate_assignment(assignment_id)
    current_attempt = validators.validate_attempts(student_id, assignment_id)
    ext = validators.validate_file_extension(submission_file.filename, assign["allowed_extensions"])
    stored_filename, file_size = await storage.save_upload_file(submission_file, student_id, assignment_id, current_attempt, ext, assign["max_size_mb"])
    student_attempts_db[f"{student_id}_{assignment_id}"] = current_attempt
    
    return {"success": True, "message": "Uploaded", "data": {"student_id": student_id, "assignment_id": assignment_id, "attempt": current_attempt, "stored_filename": stored_filename, "file_size": file_size}}