from huggingface_hub import AsyncInferenceClient, InferenceClient
from langchain_core.embeddings import Embeddings
from pydantic import BaseModel, ConfigDict, PrivateAttr, model_validator
from typing_extensions import Self


class TEIEmbeddings(BaseModel, Embeddings):
    """LangChain Embeddings wrapper for a self-hosted TEI (Text Embeddings Inference) endpoint."""

    endpoint_url: str
    """URL of the TEI endpoint, e.g. http://localhost:8081."""

    model_config = ConfigDict(extra="forbid", protected_namespaces=())

    _client: InferenceClient = PrivateAttr()
    _async_client: AsyncInferenceClient = PrivateAttr()

    @model_validator(mode="after")
    def init_clients(self) -> Self:
        self._client = InferenceClient(base_url=self.endpoint_url)
        self._async_client = AsyncInferenceClient(base_url=self.endpoint_url)
        return self

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        texts = [t.replace("\n", " ") for t in texts]
        responses = self._client.feature_extraction(text=texts)
        return responses.tolist()

    async def aembed_documents(self, texts: list[str]) -> list[list[float]]:
        texts = [t.replace("\n", " ") for t in texts]
        responses = await self._async_client.feature_extraction(text=texts)
        return responses.tolist()

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]

    async def aembed_query(self, text: str) -> list[float]:
        return (await self.aembed_documents([text]))[0]
