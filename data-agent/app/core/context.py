import asyncio
from contextvars import  ContextVar

#contextvars 就是给每个异步任务发一个"私人记事本"，让它们就算在同一线程里跑来跑去，也不会把数据搞混
request_id_ctx_var = ContextVar("request_id")