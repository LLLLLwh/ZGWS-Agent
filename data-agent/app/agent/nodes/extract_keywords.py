import asyncio

import jieba.analyse
from langgraph.runtime import Runtime

from app.agent.context import DataAgentContext
from app.agent.state import DataAgentState
from app.core.log import logger


async def extract_keywords(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    对用户的问题进行关键字提取
    """
    writer = runtime.stream_writer
    writer({"stage":"提取关键字"})
    query = state['query']

    # 允许的词性集合
    allow_pos = {
        "n",  # 名词：数据、服务器、表格
        "nr",  # 人名：张三、李四
        "ns",  # 地名：北京、上海
        "nt",  # 机构团体名：政府、学校、某公司
        "nz",  # 其他专有名词：Unicode、哈希算法、诺贝尔奖
        "v",  # 动词：运行、开发
        "vn",  # 名动词：工作、研究
        "a",  # 形容词：美丽、快速
        "an",  # 名形词：难度、合法性、复杂度
        "eng",  # 英文
        "i",  # 成语
        "l",  # 常用固定短语
    }
    #利用jieba中的关键字提取进行关键字提取
    keywords = jieba.analyse.extract_tags(query, topK=5, allowPOS=allow_pos)

    keywords = list(set(keywords + [query]))
    logger.info(f"提取的关键词为：{keywords}")
    return {"keywords": keywords}
