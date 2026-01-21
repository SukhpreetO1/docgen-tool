import os

def ensure_requirements(project_path):
    req_file = os.path.join(project_path, "requirements.md")
    if not os.path.exists(req_file):
        with open(req_file, "w") as f:
            f.write("# Project Requirements\n\n")
