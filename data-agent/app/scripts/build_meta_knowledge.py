import asyncio
from argparse import ArgumentParser
from pathlib import Path

from app.clients.es_client_manager import es_client_manager
from app.clients.embedding_client_manager import embedding_client_manager
from app.clients.mysql_client_manager import dw_mysql_client_managr, meta_mysql_client_managr
from app.clients.qdrant_client_manager import qdrant_client_manager
from app.models.mysql import metric_info_mysql
from app.repository.qdrant import metric_qdrant_repository
from app.repository.qdrant.column_qdrant_repository import ColumnQdrantRepository
from app.repository.mysql.dw_mysql_repository import DWMySQLRepository
from app.repository.mysql.meta_mysql_repository import MetaMySQLRepository
from app.repository.es.value_es_repository import ValueESRepository
from app.repository.qdrant.metric_qdrant_repository import MetricQdrantRepository
from app.service.meta_knowledge_service import MetaKnowledgeService

# 元知识构建：client -> repository -> service
async def build(config_path: Path):#
    dw_mysql_client_managr.init()#初始化client
    meta_mysql_client_managr.init()
    qdrant_client_manager.init()
    embedding_client_manager.init()
    es_client_manager.init()


    async with meta_mysql_client_managr.session_factory() as meta_session,dw_mysql_client_managr.session_factory() as dw_session:
        meta_mysql_repository = MetaMySQLRepository(meta_session)#创建meta数据库的repository实例
        dw_mysql_repository = DWMySQLRepository(dw_session)#创建dw数据仓的repository实例
        column_qdrant_repository = ColumnQdrantRepository(qdrant_client_manager.client)#创建向量索引的repository实例
        embedding_client = embedding_client_manager.client#创建embedding客户端实例
        value_es_repository = ValueESRepository(es_client_manager.client)#创建全文索引的repository实例
        metric_qdrant_repository = MetricQdrantRepository(qdrant_client_manager.client)#创建指标向量索引的repository实例

        meta_knowledge_service = MetaKnowledgeService(meta_mysql_repository = meta_mysql_repository,
                                                      dw_mysql_repository = dw_mysql_repository,
                                                      column_qdrant_repository = column_qdrant_repository,
                                                      embedding_client = embedding_client,
                                                      value_es_repository = value_es_repository,
                                                      metric_qdrant_repository = metric_qdrant_repository
                                                      )#创建service实例
        await meta_knowledge_service.build(config_path)#调用元知识服务实例的构建方法

    await dw_mysql_client_managr.close()
    await meta_mysql_client_managr.close()
    await qdrant_client_manager.close()
    await es_client_manager.close()
if __name__ == '__main__':
    #定义一个参数收集器
    parser = ArgumentParser()
    #告诉程序期待什么参数
    parser.add_argument('-c','--conf')
    #解析用户的输入
    args =parser.parse_args()
    #输入变成文件路径
    config_path = Path(args.conf)

    asyncio.run(build(config_path))