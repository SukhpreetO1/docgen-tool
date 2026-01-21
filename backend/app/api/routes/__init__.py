from app.api.routes.auth import router as auth
from app.api.routes.projects import router as projects
from app.api.routes.docs import router as docs
from app.api.routes.logs import router as logs
from app.api.routes.history import router as history

def register_routes(app):
    app.include_router(auth)
    app.include_router(projects)
    app.include_router(docs)
    app.include_router(logs)
    app.include_router(history)
