from datetime import datetime
from app.db.repositories import save_project

def register_project(name, path):
    project = {
        "name": name,
        "path": path,
        "last_scanned": datetime.utcnow()
    }
    save_project(project)
