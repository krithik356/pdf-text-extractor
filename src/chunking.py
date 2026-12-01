
from langchain_text_splitters import RecursiveCharacterTextSplitter


def parent_child_chunking(text):

    # First create larger parent chunks
    parent_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=150
    )

    parents = parent_splitter.split_text(text)

    result = []

    for parent_id, parent_text in enumerate(parents):

        # Divide each parent into smaller child chunks
        child_splitter = RecursiveCharacterTextSplitter(
            chunk_size=400,
            chunk_overlap=50
        )

        children = child_splitter.split_text(parent_text)

        for child_id, child_text in enumerate(children):

            result.append({
                "parent_id": parent_id,
                "child_id": child_id,
                "parent_text": parent_text,
                "child_text": child_text
            })

    return result

def recursive_chunking(text, chunk_size=500, overlap=50):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_text(text)

    return chunks

def fixed_size_chunking(text, chunk_size=500, overlap=50):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
