import asyncio

import yaml
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langgraph.runtime import Runtime


from app.agent.context import DataAgentContext
from app.agent.llm import llm
from app.agent.state import DataAgentState
from app.core.log import logger
from app.prompt.prompt_loader import load_prompt


async def filter_table(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    writer = runtime.stream_writer
    writer({"stage":"过滤表信息"})
    query = state['query']
    table_infos = state["table_infos"]


    #使用LLM过滤表信息
    prompt = PromptTemplate(template=load_prompt("filter_table_info"), input_variables=["query","table_infos"])
    output_parser = JsonOutputParser()
    chain = prompt | llm | output_parser
    result = await  chain.ainvoke({"query": query,"table_infos": yaml.dump(table_infos)})


    #利用模型输出过滤table_infos,模型输出示例如下：
    # {
    #     'fact_order':['order_amount','region_id'],
    #     'dim_region':['region_id','region_name']
    # }

    for table_info in table_infos[:]:#table_infos[:]表示对table_infos的浅拷贝
        if table_info["name"] not in result:
            table_infos.remove(table_info)
        else:
            selected_columns = result[table_info["name"]]
            for column in table_info["columns"][:]:
                if column["name"] not in selected_columns:
                    table_info["columns"].remove(column)

    logger.info(f"过滤后的表信息：{[table_info['name'] for table_info in table_infos]}")
    return {"table_infos": table_infos}