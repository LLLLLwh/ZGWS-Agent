import asyncio

from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine, AsyncSession, async_sessionmaker
from sqlalchemy import text


from app.conf.app_config import app_config  # 这导入的是配置实例
from app.conf.app_config import DBConfig


class MysqlClientManager:
    def __init__(self,db_config: DBConfig):
        self.engine: AsyncEngine = None
        self.db_config = db_config
        self.session_factory = None
    def _get_url(self):
        return f"mysql+aiomysql://{self.db_config.user}:{self.db_config.password}@{self.db_config.host}:{self.db_config.port}/{self.db_config.database}?charset=utf8mb4"
    #初始化客户端
    def init(self):
        self.engine = create_async_engine(url= self._get_url(),
                                          pool_size=10,#连接池大小
                                          pool_pre_ping=True)#测试连接
        self.session_factory = async_sessionmaker(self.engine, autoflush = True,expire_on_commit = False)
    #关闭客户端
    async def close(self):
        await self.engine.dispose()

dw_mysql_client_managr = MysqlClientManager(app_config.db_dw)
meta_mysql_client_managr = MysqlClientManager(app_config.db_meta)

if __name__ == '__main__':
    dw_mysql_client_managr.init()

    async def test():
        async with dw_mysql_client_managr.session_factory() as session:
            result = await session.execute(text("select * from fact_order limit 10"))
            rows = result.mappings().fetchall()
            print(type(rows))
            print(rows[0]['order_id'])
        await dw_mysql_client_managr.close()

    asyncio.run(test())


