
from sentence_transformers import SentenceTransformer


# Load the pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embedding(text):
    """
    Convert a text chunk into a numerical vector.
    """
    embedding = model.encode(text)

    return embedding.tolist()


def generate_embeddings(chunks):
    """
    Generate embeddings for multiple text chunks.
    """
    embeddings = model.encode(chunks)

    return embeddings.tolist()
