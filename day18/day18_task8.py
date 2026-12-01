text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def split_with_overlap(text, chunk_size, overlap):
    if chunk_size <= 0:
        raise ValueError("chunk_size должен быть больше 0")
    if overlap < 0:
        raise ValueError("overlap не может быть отрицательным")
    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")

    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)

    return chunks

print("overlap = 2 :",split_with_overlap(text, 7, 10))