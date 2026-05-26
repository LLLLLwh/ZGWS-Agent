from pathlib import Path
from typing import TypeVar, Type

from omegaconf import OmegaConf
T=TypeVar("T")#泛型

"""
配置加载模块
"""
# 封装一个函数加载配置文件
def load_config(config_path: Path, schema_class: Type[T]) -> T:
    context = OmegaConf.load(config_path)

    # 创建配置结构模板（用于类型检查和默认值）
    schema = OmegaConf.structured(schema_class)

    # 合并模板和实际配置，生成最终的配置对象
    config: schema_class = OmegaConf.to_object(OmegaConf.merge(schema, context))
    return config