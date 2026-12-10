text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def split_into_chunks(text, chunk_size):
    chunks = []
    for start in range(0, len(text), chunk_size):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)
    return chunks


print(split_into_chunks(text, 7))