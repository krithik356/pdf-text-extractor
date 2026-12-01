
# PDF Document Loader & Text Extractor

## Overview

A Python-based PDF text extraction tool built
using PyMuPDF.

This project extracts text from PDF documents,
processes pages individually, preserves page
numbers and saves the extracted content into
a text file.

## Features

- PDF document loading
- Page-by-page text extraction
- Page number preservation
- Text file generation
- File validation
- Error handling
- Scanned PDF detection (no OCR yet)

## Tech Stack

- Python
- PyMuPDF
- pathlib
- sys

## Project Structure

pdf-text-extractor/
├── input_pdfs/
├── output/
├── src/
│   └── extract_pdf.py
├── requirements.txt
├── .gitignore
└── README.md

## Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate into the project:

cd pdf-text-extractor

Create virtual environment:

python3 -m venv .venv

Activate environment:

source .venv/bin/activate

Install dependencies:

python -m pip install -r requirements.txt

## Usage

Place your PDF inside input_pdfs/.

Run:

python src/extract_pdf.py input_pdfs/research-paper.pdf

The extracted text will be saved in output/.

## Future Improvements

- OCR support for scanned PDFs
- Recursive text chunking
- Tokenization
- Embedding generation
- Vector database integration
- Semantic search
- RAG-based question answering


## Stage 2 – Text Preprocessing and Chunking

Implemented document preprocessing and multiple chunking strategies for preparing extracted PDF text for RAG applications.

### Features

- Text preprocessing and whitespace normalization
- Fixed-size chunking with configurable overlap
- Recursive character chunking using LangChain
- Parent-child chunking
- JSON-based chunk storage

### Chunking Configuration

| Method | Chunk Size | Overlap |
|---|---:|---:|
| Fixed-size | 500 | 50 |
| Recursive | 500 | 50 |
| Parent | 1500 | 150 |
| Child | 400 | 50 |

### Output

Generated `output/chunks.json` containing fixed-size, recursive and parent-child chunks.

### Next Steps

- Tokenization (BPE and token IDs)
- Embedding generation
- Vector database integration
- Semantic chunking