import os
from app.services.project_service import register_project
from app.services.log_service import log

def scan_projects(root_path):
    for name in os.listdir(root_path):
        path = os.path.join(root_path, name)
        if os.path.isdir(path):
            register_project(name, path)
            log("info", f"Project detected: {name}", {"path": path})
