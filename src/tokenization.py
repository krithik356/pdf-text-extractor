
import tiktoken


# Load the tokenizer encoding
encoding = tiktoken.get_encoding("cl100k_base")


def tokenize_text(text):
    """
    Convert text into token IDs.
    """
    token_ids = encoding.encode(text)

    return token_ids


def count_tokens(text):
    """
    Return the total number of tokens.
    """
    token_ids = tokenize_text(text)

    return len(token_ids)


def decode_tokens(token_ids):
    """
    Convert token IDs back into text.
    """
    text = encoding.decode(token_ids)

    return text



from src.tokenization import (
    tokenize_text,
    count_tokens,
    decode_tokens
)


text = "I love machine learning and artificial intelligence."

# Convert text into token IDs
token_ids = tokenize_text(text)

# Count tokens
total_tokens = count_tokens(text)

# Convert IDs back into text
decoded_text = decode_tokens(token_ids)


print("Original text:", text)

print("\nToken IDs:", token_ids)

print("\nTotal tokens:", total_tokens)

print("\nDecoded text:", decoded_text)
