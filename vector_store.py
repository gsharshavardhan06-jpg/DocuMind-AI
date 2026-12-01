
import faiss
import numpy as np

from embeddings import generate_embeddings


def create_vector_store(chunks):
    if not chunks:
        raise ValueError("No document text found.")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    vectors = np.array(embeddings, dtype="float32")

    faiss.normalize_L2(vectors)

    dimension = vectors.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(vectors)

    return index


def search_documents(question, index, chunks, top_k=5):

    question_embedding = generate_embeddings([question])

    question_vector = np.array(
        question_embedding,
        dtype="float32"
    )

    faiss.normalize_L2(question_vector)

    scores, indices = index.search(
        question_vector,
        min(top_k, index.ntotal)
    )

    results = []

    for score, i in zip(scores[0], indices[0]):
        if i >= 0:
            results.append({
                **chunks[int(i)],
                "score": float(score)
            })

    return results
