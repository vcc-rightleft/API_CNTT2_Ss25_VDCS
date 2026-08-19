import os
import uuid
from pathlib import Path
from fastapi import UploadFile, HTTPException

def generate_safe_filename(student_id, assignment_id, attempt, ext):
    return f"{student_id}_assignment_{assignment_id}_attempt_{attempt}_{uuid.uuid4().hex[:4]}{ext}"

async def save_upload_file(upload_file: UploadFile, student_id: str, assignment_id: int, attempt: int, ext: str, max_size_mb: int):
    safe_filename = generate_safe_filename(student_id, assignment_id, attempt, ext)
    save_dir = Path(f"storage/submissions/assignment_{assignment_id}/{student_id}")
    save_dir.mkdir(parents=True, exist_ok=True)
    file_path = save_dir / safe_filename
    max_bytes = max_size_mb * 1024 * 1024
    saved_bytes = 0
    try:
        with open(file_path, "wb") as buffer:
            while chunk := await upload_file.read(1024 * 1024):
                saved_bytes += len(chunk)
                if saved_bytes > max_bytes:
                    buffer.close(); os.remove(file_path)
                    raise HTTPException(status_code=400, detail="Size exceeds limit.")
                buffer.write(chunk)
        if saved_bytes == 0:
            os.remove(file_path)
            raise HTTPException(status_code=400, detail="Empty file.")
        return safe_filename, saved_bytes
    except HTTPException: raise
    except Exception:
        if file_path.exists(): os.remove(file_path)
        raise HTTPException(status_code=500, detail="Internal error.")