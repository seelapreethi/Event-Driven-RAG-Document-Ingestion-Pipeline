import chromadb


class VectorDBClient:

    def __init__(self, host="localhost", port=8000):

        self.client = chromadb.HttpClient(
            host=host,
            port=port
        )

        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def add_document(
        self,
        doc_id,
        content,
        embedding,
        metadata
    ):

        existing = self.collection.get(
            ids=[doc_id]
        )

        if existing["ids"]:
            print(f"[VECTOR DB] {doc_id} already exists")
            return

        self.collection.add(
            ids=[doc_id],
            documents=[content],
            embeddings=[embedding],
            metadatas=[metadata]
        )

        print(f"[VECTOR DB] Added {doc_id}")

    def search_documents(
        self,
        query_embedding,
        n_results=3
    ):

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        formatted = []

        if results["documents"]:

            for i in range(len(results["documents"][0])):

                formatted.append({
                    "document_id": results["ids"][0][i],
                    "content": results["documents"][0][i],
                    "distance": results["distances"][0][i]
                })

        return formatted