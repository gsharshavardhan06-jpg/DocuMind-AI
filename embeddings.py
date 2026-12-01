
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def create_chunks(documents, chunk_size=1000, overlap=200):
    chunks = []

    for document in documents:
        text = document["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size

            chunks.append({
                "text": text[start:end],
                "file_name": document["file_name"],
                "page": document["page"]
            })

            if end >= len(text):
                break

            start += chunk_size - overlap

    return chunks


def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    return genai.Client(api_key=api_key)

def generate_embeddings(texts):
    client = get_client()

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts
    )

    return [
        embedding.values
        for embedding in response.embeddings
    ]
