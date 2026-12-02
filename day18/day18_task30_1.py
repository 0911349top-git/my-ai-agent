from pathlib import Path

text = Path("normalized/git.txt").read_text(encoding="utf-8")

minimum_length = 30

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
       
        chunk = text[start:start + chunk_size].strip()  # Удаляем пробелы по краям чанка
        
        if chunk == "": # Не сохраняем пустой чанк
            continue

        if len(chunk) < minimum_length: # Слишком короткий последний чанк
                  
            if chunks: # Если это короткий хвост, приклеиваем его к предыдущему
                chunks[-1] += chunk
            continue

        chunks.append(chunk)

    return chunks

result = split_with_overlap(text, 200, 10)

print("Количество чанков:", len(result))
print("overlap = 10 :", result)
