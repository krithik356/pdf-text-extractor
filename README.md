## Stage 3 – Tokenization

Implemented tokenization using tiktoken.

### Features

- Text-to-token conversion
- Token ID generation
- Token counting
- Token ID-to-text decoding
- Token counting for fixed-size chunks
- Token counting for recursive chunks
- Tokenization report generation

### Tokenizer

- Library: tiktoken
- Encoding: cl100k_base

### Output

Generated `output/tokenization_report.json` containing token counts for the document and its chunks.