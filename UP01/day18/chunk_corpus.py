from pathlib import Path
import csv

def split_with_overlap(text, chunk_size, overlap, minimum_length=30): # 3.разделить текст на чанки; + 9.не сохранять слишком короткие фрагменты = minimum_length=30;
    if chunk_size <= 0: # 6.проверить корректность параметров;
        raise ValueError("chunk_size должен быть больше 0")
    if overlap < 0:
        raise ValueError("overlap не может быть отрицательным")
    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")

    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size].strip() # 7.удалять пробелы по краям чанка;
        if len(chunk) >= minimum_length: # 8.не сохранять пустые чанки;
            chunks.append(chunk)

    return chunks

source_dir = Path("normalized")
chunks_dir = Path("chunks")
chunks_dir.mkdir(exist_ok=True) # 13.создать папку chunks;

files = list(source_dir.glob("*.txt")) # 1. найти все TXT-файлы в normalized;
all_chunks = []

for file_path in files:
    text = file_path.read_text(encoding="utf-8") # 2. прочитать каждый документ;
    chunks = split_with_overlap(text, 300, 20) # 4.использовать chunk_size не меньше 200 символов + overlap = 20

    for chunk_id, chunk in enumerate(chunks): # 11.сохранять chunk_id;
        data = {
            "source": file_path.name,
            "chunk_id": chunk_id,
            "text": chunk
        }
        all_chunks.append(data)

        source_stem = file_path.stem
        filename = f"{source_stem}_chunk_{chunk_id}.txt"
        output_path = chunks_dir / filename
        output_path.write_text(chunk, encoding="utf-8")

with open("chunks_summary.csv", "w", encoding="utf-8", newline="") as file: # 10.сохранять source; 15.создать chunks_summary.csv;
    writer = csv.writer(file)
    writer.writerow(["source", "chunk_id", "length"])
    for chunk in all_chunks:
        writer.writerow([
            chunk["source"],
            chunk["chunk_id"],
            len(chunk["text"]) # 12.сохранять length;
        ])



# Считаем общую сумму символов во всех чанках
total_length = sum(len(chunk["text"]) for chunk in all_chunks)
total_chunks = len(all_chunks)

# Вычисляем среднюю длину, защищаясь от деления на ноль (если чанков вдруг 0)
if total_chunks > 0:
    average_length = total_length / total_chunks
else:
    average_length = 0

print("Документов:", len(files)) # 16.вывести число документов;
print("Всего чанков:", len(all_chunks)) # 17.вывести общее число чанков;
print("Средняя длина чанка: ", average_length) #18.вычислить среднюю длину чанка.