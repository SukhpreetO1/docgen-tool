from datetime import datetime
from app.db.mongo import get_collection

watch_paths_col = get_collection("watch_paths")
projects_col = get_collection("projects")
doc_runs_col = get_collection("doc_runs")
logs_col = get_collection("logs")
actions_col = get_collection("action_history")


def get_watch_paths():
    return list(watch_paths_col.find({"enabled": True}))


def save_project(project):
    projects_col.update_one(
        {"path": project["path"]},
        {"$set": project},
        upsert=True
    )


def save_doc_run(data):
    doc_runs_col.insert_one(data)


def save_log(log):
    logs_col.insert_one(log)


def save_action(action):
    actions_col.insert_one(action)
