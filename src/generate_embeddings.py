
import json
from pathlib import Path

from src.embeddings import generate_embeddings


# Project paths
INPUT_FILE = Path("output/chunks.json")
OUTPUT_FILE = Path("output/embeddings.json")


def main():
    # Read the existing chunks
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Get recursive chunks
    chunks = data["recursive"]

    print("Total chunks:", len(chunks))

    # Generate embeddings for all chunks
    embeddings = generate_embeddings(chunks)

    # Combine each chunk with its embedding
    embedded_chunks = []

    for index, (chunk, embedding) in enumerate(
        zip(chunks, embeddings)
    ):
        embedded_chunks.append({
            "chunk_id": index,
            "text": chunk,
            "embedding": embedding
        })

    # Save the embeddings
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(embedded_chunks, file)

    print("\nEmbedding generation completed!")
    print("Total embedded chunks:", len(embedded_chunks))
    print("Embedding dimensions:", len(embeddings[0]))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
