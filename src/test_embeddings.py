
from src.embeddings import generate_embedding

text = "Machine learning helps computers learn from data."

embedding = generate_embedding(text)

print("Original text:", text)
print("\nEmbedding dimensions:", len(embedding))
print("\nFirst 10 values:", embedding[:10])
