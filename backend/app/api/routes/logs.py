from fastapi import APIRouter, Depends
from app.api.permission_dependency import permission_required
from app.db.mongo import get_collection
from app.api.schemas import LogOut

router = APIRouter(prefix="/api/logs", tags=["Logs"])
logs_col = get_collection("logs")

@router.get(
    "/",
    response_model=list[LogOut],
    dependencies=[Depends(permission_required("VIEW_LOGS"))]
)
def get_logs():
    return list(logs_col.find({}, {"_id": 0}))
