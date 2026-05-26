import uuid

from fastapi import FastAPI,Request

from app.api.routers.query_router import query_router
from app.core.context import request_id_ctx_var
from app.core.lifespan import lifespan

app = FastAPI(lifespan=lifespan)


app.include_router(query_router)

@app.middleware("http")#添加中间件
async def add_process_time_header(request: Request, call_next):
    # 路径函数调用之前
    request_id_ctx_var.set(uuid.uuid4())
    #调用路径函数
    response = await call_next(request)

    #路径函数调用之后,这里先不干嘛

    return response