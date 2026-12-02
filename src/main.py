
import json
from pathlib import Path
from src.tokenization import count_tokens

from src.preprocess import clean_text
from src.chunking import (
    fixed_size_chunking,
    recursive_chunking,
    parent_child_chunking
)


# Load extracted PDF text
input_path = Path("output/research_paper.txt")

if not input_path.exists():
    raise FileNotFoundError("Extracted text file not found.")

text = input_path.read_text(encoding="utf-8")

print("Original characters:", len(text))


# Step 1: Preprocess
cleaned_text = clean_text(text)

print("Cleaned characters:", len(cleaned_text))


# Step 2: Fixed-size chunking
fixed_chunks = fixed_size_chunking(cleaned_text)

print("Fixed chunks:", len(fixed_chunks))


# Step 3: Recursive chunking
recursive_chunks = recursive_chunking(cleaned_text)

print("Recursive chunks:", len(recursive_chunks))


# Step 4: Parent-child chunking
parent_child_chunks = parent_child_chunking(cleaned_text)

print("Parent-child records:", len(parent_child_chunks))


# Step 5: Count tokens in the original document
document_tokens = count_tokens(cleaned_text)

print("Original document tokens:", document_tokens)


# Count tokens in fixed-size chunks
fixed_token_counts = [
    count_tokens(chunk) for chunk in fixed_chunks
]

print(
    "Fixed chunks - total tokens:",
    sum(fixed_token_counts)
)

print(
    "Fixed chunks - maximum tokens:",
    max(fixed_token_counts, default=0)
)


# Count tokens in recursive chunks
recursive_token_counts = [
    count_tokens(chunk) for chunk in recursive_chunks
]

print(
    "Recursive chunks - total tokens:",
    sum(recursive_token_counts)
)

print(
    "Recursive chunks - maximum tokens:",
    max(recursive_token_counts, default=0)
)


# Count tokens in child chunks
child_token_counts = [
    count_tokens(item["child_text"])
    for item in parent_child_chunks
]

print(
    "Parent-child - total child tokens:",
    sum(child_token_counts)
)

print(
    "Parent-child - maximum child tokens:",
    max(child_token_counts, default=0)
)


# Save tokenization report
token_report = {
    "document_tokens": document_tokens,

    "fixed_size": {
        "total_chunks": len(fixed_chunks),
        "total_tokens": sum(fixed_token_counts),
        "chunk_token_counts": fixed_token_counts
    },

    "recursive": {
        "total_chunks": len(recursive_chunks),
        "total_tokens": sum(recursive_token_counts),
        "chunk_token_counts": recursive_token_counts
    },

    "parent_child": {
        "total_child_chunks": len(parent_child_chunks),
        "total_tokens": sum(child_token_counts),
        "chunk_token_counts": child_token_counts
    }
}

Path("output/tokenization_report.json").write_text(
    json.dumps(token_report, indent=4),
    encoding="utf-8"
)

print("Tokenization report generated successfully!")

# Save the results
output_path = Path("output/chunks.json")

results = {
    "fixed_size": fixed_chunks,
    "recursive": recursive_chunks,
    "parent_child": parent_child_chunks
}

output_path.write_text(
    json.dumps(results, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

print("Chunking completed successfully!")
print("Results saved to:", output_path)
