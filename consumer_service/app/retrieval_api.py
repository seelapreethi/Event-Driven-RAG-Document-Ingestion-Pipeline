import os

from fastapi import FastAPI
from pydantic import BaseModel

from .embedding_model import EmbeddingModel
from .vector_db_client import VectorDBClient


app = FastAPI()

embedding_model = EmbeddingModel()

vector_db_client = VectorDBClient(
    host=os.getenv("VECTOR_DB_HOST", "localhost"),
    port=int(os.getenv("VECTOR_DB_PORT", 8000))
)


class QueryRequest(BaseModel):

    query_text: str
    top_k: int = 3


@app.post("/search")
async def search_documents(request: QueryRequest):

    query_embedding = embedding_model.generate_embedding(
        request.query_text
    )

    results = vector_db_client.search_documents(
        query_embedding,
        request.top_k
    )

    return results