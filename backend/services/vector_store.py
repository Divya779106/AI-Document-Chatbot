
import chromadb
from uuid import uuid4

# Create persistent ChromaDB client
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Create or retrieve collection
collection = client.get_or_create_collection(
    name="document_collection"
)


def store_chunks(chunks, embeddings, filename):

    ids = []
    documents = []
    metadatas = []

    document_id = str(uuid4())

    for index, chunk in enumerate(chunks):

        ids.append(f"{document_id}_{index}")

        documents.append(chunk["text"])

        metadatas.append({
            "filename": filename,
            "page_number": chunk["page_number"],
            "document_id": document_id
        })

    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    return {
        "document_id": document_id,
        "stored_chunks": len(chunks)
    }

def search_chunks(query_embedding, top_k=3):

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_chunks),
        include=["documents", "metadatas", "distances"]
    )

    matched_chunks = []

    for i in range(len(results["documents"][0])):

        matched_chunks.append({
            "text": results["documents"][0][i],
            "filename": results["metadatas"][0][i]["filename"],
            "page_number": results["metadatas"][0][i]["page_number"],
            "distance": results["distances"][0][i]
        })

    return matched_chunks
