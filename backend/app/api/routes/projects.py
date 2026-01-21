from fastapi import APIRouter, Depends, Request
from app.middleware.rate_limiter import limiter, dynamic_limit
from app.api.permission_dependency import permission_required
from app.db.mongo import get_collection
from app.api.schemas import ProjectOut

router = APIRouter(prefix="/api/projects", tags=["Projects"])
projects_col = get_collection("projects")

@router.get(
    "/",
    response_model=list[ProjectOut],
    dependencies=[Depends(permission_required("VIEW_PROJECTS"))]
)
@limiter.limit(dynamic_limit("api"))
def list_projects():
    return list(projects_col.find({}, {"_id": 0}))
