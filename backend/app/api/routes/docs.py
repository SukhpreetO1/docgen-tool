from fastapi import APIRouter, Depends
from app.api.permission_dependency import permission_required
from app.db.mongo import get_collection
from app.api.schemas import DocRunOut

router = APIRouter(prefix="/api/docs", tags=["Docs"])
doc_runs = get_collection("doc_runs")

@router.get(
    "/runs",
    response_model=list[DocRunOut],
    dependencies=[Depends(permission_required("VIEW_DOC_RUNS"))]
)
def doc_history():
    return list(doc_runs.find({}, {"_id": 0}))
