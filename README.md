# ZGWS-Agent
Agent 掌柜问数是一个面向电商零售场景的 LangGraph 智能体工作流的 Text-to-SQL 系统。它通过 jieba 分词与 LLM 提 取关键词，并行调用 Qdrant 向量检索字段/指标、Elasticsearch 全文检索取值，再由 LangGraph 编排的工作流对检索结果进行合并、 过滤、SQL 生成与自纠错，最终将自然语言问题转换为可执行的 SQL 并流式返回结果。
