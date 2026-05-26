
from dataclasses import dataclass
from pathlib import Path

from omegaconf import OmegaConf

from app.conf.config_loader import load_config


# 日志配置 - 定义日志输出的相关参数
@dataclass
class File:
    enable: bool          # 是否启用文件日志
    level: str            # 日志级别（如 DEBUG, INFO, WARNING, ERROR）
    path: str             # 日志文件存储路径
    rotation: str         # 日志文件轮转策略（如按大小或时间分割）
    retention: str        # 日志文件保留时长（如 "7 days"）


@dataclass
class Console:
    enable: bool          # 是否启用控制台日志输出
    level: str            # 控制台日志级别


@dataclass
class LoggingConfig:
    file: File            # 文件日志配置
    console: Console      # 控制台日志配置


# 数据库配置 - 用于连接 MySQL 等关系型数据库
@dataclass
class DBConfig:
    host: str             # 数据库服务器地址
    port: int             # 数据库端口号
    user: str             # 登录用户名
    password: str         # 登录密码
    database: str         # 要连接的数据库名称


# Qdrant 向量数据库配置 - 用于语义搜索
@dataclass
class QdrantConfig:
    host: str             # Qdrant 服务器地址
    port: int             # Qdrant 服务端口
    embedding_size: int   # 向量维度大小（需与 Embedding 模型输出一致）


# Embedding 模型服务配置 - 用于将文字转换为向量
@dataclass
class EmbeddingConfig:
    host: str             # Embedding 服务地址
    port: int             # Embedding 服务端口
    model: str            # 使用的模型名称（如 bge-large-zh-v1.5）


# Elasticsearch 全文搜索引擎配置
@dataclass
class ESConfig:
    host: str             # Elasticsearch 服务器地址
    port: int             # Elasticsearch 服务端口
    index_name: str       # 默认使用的索引名称（相当于表名）


# 大语言模型配置 - 用于 AI 对话和推理
@dataclass
class LLMConfig:
    model_name: str       # 大模型名称（如 gpt-4, qwen 等）
    api_key: str          # API 访问密钥


# 应用总配置 - 整合所有子模块的配置信息
@dataclass
class AppConfig:
    logging: LoggingConfig    # 日志配置
    db_meta: DBConfig         # 元数据库配置（存系统元数据）
    db_dw: DBConfig           # 数据仓库配置（存业务数据）
    qdrant: QdrantConfig      # 向量数据库配置
    embedding: EmbeddingConfig # Embedding 模型配置
    es: ESConfig              # 全文搜索引擎配置
    llm: LLMConfig            # 大语言模型配置


# 加载配置文件：从 app_config.yaml 读取实际配置值
config_file = Path(__file__).parents[2] / 'conf' / 'app_config.yaml'

app_config: AppConfig = load_config(config_file, AppConfig)


if __name__ == '__main__':
    # 测试：打印 Elasticsearch 的主机地址
    print(app_config.es.host)