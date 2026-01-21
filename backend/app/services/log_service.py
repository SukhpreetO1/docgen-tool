from loguru import logger
from datetime import datetime
from app.db.repositories import save_log
from backend.app.services.metrics_service import ERRORS_TOTAL

def setup_logger(log_file: str):
    logger.add(log_file, rotation="10 MB")

def log(level: str, message: str, meta=None):
    if level == "error":
        ERRORS_TOTAL.inc()
    
    record = {
        "level": level,
        "message": message,
        "meta": meta or {},
        "timestamp": datetime.utcnow()
    }
    save_log(record)

    if level == "error":
        logger.error(message)
    else:
        logger.info(message)
