from pydantic import BaseModel


class  QuerySchemas(BaseModel):
    query: str