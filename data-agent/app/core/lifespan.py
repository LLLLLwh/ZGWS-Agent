from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.clients.embedding_client_manager import embedding_client_manager
from app.clients.es_client_manager import es_client_manager
from app.clients.mysql_client_manager import meta_mysql_client_managr, dw_mysql_client_managr
from app.clients.qdrant_client_manager import qdrant_client_manager


@asynccontextmanager
async def lifespan(app: FastAPI):# 应用生命周期管理
    # Fastapi应用启动前执行
    embedding_client_manager.init()
    qdrant_client_manager.init()
    es_client_manager.init()
    meta_mysql_client_managr.init()
    dw_mysql_client_managr.init()
    yield
    # Fastapi应用结束前执行
    await qdrant_client_manager.close()
    await es_client_manager.close()
    await meta_mysql_client_managr.close()
    await dw_mysql_client_managr.close()