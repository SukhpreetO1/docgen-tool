from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from app.core.generator import generate_docs
from app.services.log_service import log
import time


class ChangeHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return
        project_path = event.src_path.split("/")[0]
        generate_docs(project_path)
        log("info", "File change detected", {"path": event.src_path})


def start_watcher(paths):
    observer = Observer()
    handler = ChangeHandler()

    for path in paths:
        observer.schedule(handler, path, recursive=True)

    observer.start()
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
