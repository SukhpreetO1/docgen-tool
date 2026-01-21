import os
import time
import logging
from datetime import datetime
from dotenv import load_dotenv
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# ========================
# LOAD ENV
# ========================
load_dotenv()

WATCH_PATHS = os.getenv("WATCH_PATHS").split(",")
DOCS_DIR_NAME = os.getenv("DOCS_DIR_NAME", "docs")
REQ_FILE = os.getenv("REQ_FILE_NAME", "requirements.md")
LOG_BASE_DIR = os.getenv("LOG_BASE_DIR", "/app/logs")
SLEEP_INTERVAL = int(os.getenv("SLEEP_INTERVAL", 5))

# ========================
# LOGGING SETUP
# ========================
today = datetime.now().strftime("%Y-%m-%d")
now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

log_dir = os.path.join(LOG_BASE_DIR, today)
os.makedirs(log_dir, exist_ok=True)

log_file = os.path.join(log_dir, f"logs_{now}.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("DocGen")

# ========================
# CORE FUNCTIONS
# ========================
def today_str():
    return datetime.now().strftime("%Y-%m-%d")

def is_project(path):
    return os.path.isdir(path) and not path.endswith(DOCS_DIR_NAME)

def ensure_requirements(project_path):
    req_path = os.path.join(project_path, REQ_FILE)
    if not os.path.exists(req_path):
        logger.info(f"Creating requirements.md for {project_path}")
        with open(req_path, "w") as f:
            f.write(f"""# Project Requirements

## Project Name
{os.path.basename(project_path)}

## Frontend
- Version:
- Packages:
- Run Command:
- Install Command:

## Backend
- Version:
- Packages:
- Run Command:
- Install Command:

## Setup Steps
- 
""")

def generate_docs(project_path):
    docs_root = os.path.join(project_path, DOCS_DIR_NAME, today_str())
    os.makedirs(docs_root, exist_ok=True)

    for doc in ["doc-1.md", "doc-2.md"]:
        doc_path = os.path.join(docs_root, doc)
        if not os.path.exists(doc_path):
            logger.info(f"Creating {doc} for {project_path}")
            with open(doc_path, "w") as f:
                f.write(f"# Auto Documentation\nGenerated on {today_str()}\n")

    ensure_requirements(project_path)

def scan_existing_projects():
    logger.info("Scanning existing projects...")
    for root in WATCH_PATHS:
        if not os.path.exists(root):
            logger.warning(f"Watch path not found: {root}")
            continue

        for name in os.listdir(root):
            project_path = os.path.join(root, name)
            if is_project(project_path):
                generate_docs(project_path)

# ========================
# WATCHER
# ========================
class ChangeHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return

        for root in WATCH_PATHS:
            if event.src_path.startswith(root):
                project_name = event.src_path.replace(root, "").strip("/").split("/")[0]
                project_path = os.path.join(root, project_name)
                logger.info(f"Change detected in {project_path}")
                generate_docs(project_path)

# ========================
# MAIN
# ========================
if __name__ == "__main__":
    logger.info("🚀 DocGen Service Started")

    scan_existing_projects()

    observer = Observer()
    handler = ChangeHandler()

    for path in WATCH_PATHS:
        observer.schedule(handler, path, recursive=True)
        logger.info(f"Watching path: {path}")

    observer.start()

    try:
        while True:
            time.sleep(SLEEP_INTERVAL)
    except KeyboardInterrupt:
        observer.stop()
        logger.info("DocGen Service Stopped")

    observer.join()
