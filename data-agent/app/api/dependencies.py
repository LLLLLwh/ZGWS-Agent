# FastAPI 依赖注入：集中管理所有 endpoint 所需的依赖（数据库会话、各类 repository、embedding 客户端等）
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.clients.embedding_client_manager import embedding_client_manager
from app.clients.es_client_manager import es_client_manager
from app.clients.mysql_client_manager import meta_mysql_client_managr, dw_mysql_client_managr
from app.clients.qdrant_client_manager import qdrant_client_manager
from app.clients.tei_embeddings import TEIEmbeddings
from app.repository.es.value_es_repository import ValueESRepository
from app.repository.mysql.dw_mysql_repository import DWMySQLRepository
from app.repository.mysql.meta_mysql_repository import MetaMySQLRepository
from app.repository.qdrant.column_qdrant_repository import ColumnQdrantRepository
from app.repository.qdrant.metric_qdrant_repository import MetricQdrantRepository
from app.service.query_service import QueryService


async def get_meta_session():
    async with meta_mysql_client_managr.session_factory() as session:
        yield session


async def get_dw_session():
    async with dw_mysql_client_managr.session_factory() as session:
        yield session


async def get_embedding_client():
    return embedding_client_manager.client


async def get_column_qdrant_repository():
    return ColumnQdrantRepository(client=qdrant_client_manager.client)

async def get_value_es_repository():
    return ValueESRepository(es_client_manager.client)

async def get_metric_qdrant_repository():
    return MetricQdrantRepository(client=qdrant_client_manager.client)

async def get_meta_mysql_repository(session:AsyncSession = Depends(get_meta_session)):
    return MetaMySQLRepository(session)
async def get_dw_mysql_repository(session:AsyncSession = Depends(get_dw_session)):
    return DWMySQLRepository(session)

async def get_query_service(
        embedding_client: TEIEmbeddings=Depends(get_embedding_client),
        column_qdrant_repository: ColumnQdrantRepository = Depends(get_column_qdrant_repository),
        value_es_repository: ValueESRepository = Depends(get_value_es_repository),
        metric_qdrant_repository: MetricQdrantRepository = Depends(get_metric_qdrant_repository),
        meta_mysql_repository: MetaMySQLRepository = Depends(get_meta_mysql_repository),
        dw_mysql_repository: DWMySQLRepository = Depends(get_dw_mysql_repository)
) -> QueryService:
    return QueryService(
        embedding_client=embedding_client,
        column_qdrant_repository=column_qdrant_repository,
        value_es_repository=value_es_repository,
        metric_qdrant_repository=metric_qdrant_repository,
        meta_mysql_repository=meta_mysql_repository,
        dw_mysql_repository=dw_mysql_repository

    )