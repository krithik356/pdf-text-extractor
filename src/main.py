
import json
from pathlib import Path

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
