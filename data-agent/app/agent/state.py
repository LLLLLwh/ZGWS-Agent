from typing import TypedDict

from app.models.es.value_info_es import ValueInfoES
from app.models.qdrant.Column_Info_Qdrant import ColumnInfoQdrant
from app.models.qdrant.metric_info_qdrant import MetricInfoQdrant


class ColumnInfoState(TypedDict):
    name: str
    type: str
    role: str
    examples: list
    description: str
    alias: list[str]

class TableInfoState(TypedDict):
    name: str
    role: str
    description: str
    columns: list[ColumnInfoState]



class MetricInfoState(TypedDict):
    name: str
    description: str
    relevant_columns: list[str]
    alias: list[str]

class DateInfoState(TypedDict):
    date: str
    weekday: str
    quarter: str

class DBInfoState(TypedDict):
    dialect: str
    version: str

class DataAgentState(TypedDict):
    error : str #检验sql时可能报的错误
    query: str #输入的查询
    keywords: list[str]#提取的关键词
    retrieved_columns: list[ColumnInfoQdrant]
    retrieved_values: list[ValueInfoES]
    retrieved_metrics: list[MetricInfoQdrant]
    table_infos: list[TableInfoState] #合并之后的表信息
    metric_infos: list[MetricInfoState]#合并之后的指标信息
    date_info: DateInfoState
    db_info: DBInfoState
    sql : str