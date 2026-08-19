import re
import os
from datetime import datetime
from fastapi import HTTPException
from database import assignments_db, student_attempts_db

def validate_student(student_id: str, student_name: str):
    if not re.match(r"^SV\d{6}$", student_id):
        raise HTTPException(status_code=400, detail="Invalid student_id format.")
    clean_name = student_name.strip()
    if not clean_name: raise HTTPException(status_code=400, detail="Empty name.")
    return student_id, clean_name

def validate_assignment(assignment_id: int):
    assign = assignments_db.get(assignment_id)
    if not assign: raise HTTPException(status_code=404, detail="Not found.")
    if not assign["is_open"]: raise HTTPException(status_code=409, detail="Closed.")
    if datetime.now() > datetime.fromisoformat(assign["deadline"]): raise HTTPException(status_code=409, detail="Past deadline.")
    return assign

def validate_attempts(student_id: str, assignment_id: int):
    key = f"{student_id}_{assignment_id}"
    attempts = student_attempts_db.get(key, 0)
    if attempts >= 3: raise HTTPException(status_code=409, detail="Max attempts.")
    return attempts + 1

def validate_file_extension(filename: str, allowed_extensions: list):
    if not filename: raise HTTPException(status_code=400, detail="No filename.")
    ext = os.path.splitext(filename)[1].lower()
    if ext not in allowed_extensions: raise HTTPException(status_code=400, detail="Invalid extension.")
    return ext