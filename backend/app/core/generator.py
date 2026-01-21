import os
from datetime import datetime
from app.services.requirements_service import ensure_requirements
from app.db.repositories import save_doc_run
from app.services.log_service import log
from app.services.notification_service import notify
from app.services.audit_service import audit
from app.services.metrics_service import (
    DOC_RUNS_TOTAL,
    DOC_RUNS_FAILED,
    DOC_RUN_DURATION
)

def generate_docs(project_path):
    audit("DOC_RUN_SUCCESS", "system", project_path)
    notify("DOC_RUN_SUCCESS", {"project": project_path})
    DOC_RUNS_TOTAL.inc()

    with DOC_RUN_DURATION.time():
        try:
            date = datetime.utcnow().strftime("%Y-%m-%d")
            docs_path = os.path.join(project_path, "docs", date)
            os.makedirs(docs_path, exist_ok=True)

            for doc in ["doc-1.md", "doc-2.md"]:
                file_path = os.path.join(docs_path, doc)
                if not os.path.exists(file_path):
                    with open(file_path, "w") as f:
                        f.write(f"# Auto generated on {date}\n")

            ensure_requirements(project_path)

            save_doc_run({
                "project_path": project_path,
                "date": date,
                "status": "SUCCESS",
                "created_at": datetime.utcnow()
            })

            log("info", "Docs generated", {"project": project_path})
        except Exception as e:
            audit("DOC_RUN_FAILED", "system", project_path, {"error": str(e)})
            notify("DOC_RUN_FAILED", {"project": project_path, "error": str(e)})
            DOC_RUNS_FAILED.inc()
            raise