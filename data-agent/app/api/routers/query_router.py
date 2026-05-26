from fastapi import APIRouter, Depends
from starlette.responses import StreamingResponse

from app.api.dependencies import get_query_service
from app.api.schemas.query_schemas import QuerySchemas
from app.service import query_service
from app.service.query_service import QueryService

query_router = APIRouter()


@query_router.post("/api/query")
async def query(query: QuerySchemas,query_service: QueryService =Depends(get_query_service)):
    return StreamingResponse(query_service.query(query.query),media_type="text/event-stream")