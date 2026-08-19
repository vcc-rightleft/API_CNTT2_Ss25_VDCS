from datetime import datetime

assignments_db = {
    1: {"id": 1, "title": "FastAPI CRUD", "deadline": "2026-08-15T23:59:59", "allowed_extensions": [".zip", ".pdf"], "max_size_mb": 20, "is_open": True},
    2: {"id": 2, "title": "Python Final", "deadline": "2026-07-20T23:59:59", "allowed_extensions": [".zip"], "max_size_mb": 50, "is_open": False},
    3: {"id": 3, "title": "Test Assignment", "deadline": "2026-12-31T23:59:59", "allowed_extensions": [".zip", ".pdf"], "max_size_mb": 20, "is_open": True}
}
student_attempts_db = {}