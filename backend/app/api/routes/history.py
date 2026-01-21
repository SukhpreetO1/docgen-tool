from fastapi import APIRouter, Depends
from app.api.permission_dependency import permission_required
from app.db.mongo import get_collection

router = APIRouter(prefix="/api/history", tags=["History"])
history_col = get_collection("action_history")

@router.get(
    "/",
    dependencies=[Depends(permission_required("VIEW_HISTORY"))]
)
def get_history():
    return list(history_col.find({}, {"_id": 0}))
