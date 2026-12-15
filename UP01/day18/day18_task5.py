text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def split_with_overlap(text, chunk_size, overlap):
    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)

    return chunks

print("overlap = 0 :",split_with_overlap(text, 7, 0))
print("overlap = 2 :",split_with_overlap(text, 7, 2))