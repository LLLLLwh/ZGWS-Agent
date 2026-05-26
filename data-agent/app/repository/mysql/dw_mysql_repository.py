from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


class DWMySQLRepository:
    def __init__(self,session: AsyncSession):
        self.sesion = session

    async def get_column_types(self, table_name: str):
        sql = f"show columns from {table_name}"
        result = await self.sesion.execute(text(sql))
        return {row.Field: row.Type for row in result.fetchall()}

    async def get_column_values(self, table_name: str, column_name: str, limit: int):
        sql = f"select distinct {column_name} from {table_name} limit {limit}"
        result = await self.sesion.execute(text(sql))
        #return [row[0] for row in result.fetchall()]
        return  result.scalars().fetchall()


    async def get_db_info(self):
        result = await self.sesion.execute(text("select version()"))
        version = result.scalar()
        dialect = self.sesion.get_bind().dialect.name

        return {"dialect": dialect, "version": version}


    async def validate_sql(self, sql: str):
         await self.sesion.execute(text(f"explain {sql}"))

    async def execute_sql(self, sql: str):
        result = await self.sesion.execute(text(sql))
        return [dict(row) for row in result.mappings().fetchall()]