from pathlib import Path
from sentence_transformers import SentenceTransformer

# Путь к папке chunks рядом со скриптом
base_dir = Path(__file__).parent
chunks_dir = base_dir / "chunks"

print("Загрузка модели...", flush=True)
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

# 2. Читаем чанки из папки chunks
chunks = []

# Ищем только файлы *_chunk_*.txt
for file_path in sorted(chunks_dir.glob("*_chunk_*.txt")):
    text = file_path.read_text(encoding="utf-8").strip()
    if not text:
        continue

    # git_chunk_0 -> source="git.txt", chunk_id=0
    stem = file_path.stem  # "git_chunk_0"
    source_part, id_part = stem.rsplit("_chunk_", 1)

    chunks.append({
        "source": f"{source_part}.txt",
        "chunk_id": int(id_part),
        "text": text
    })

print(f"Загружено чанков: {len(chunks)}", flush=True)

if not chunks:
    raise SystemExit("Чанки не найдены. Проверьте папку chunks.")

# 3. Кодируем все чанки в эмбеддинги
texts = [chunk["text"] for chunk in chunks]
chunk_embeddings = model.encode(texts)

# 4. Вопрос пользователя
query = input("Введите вопрос: ")
query_embedding = model.encode(query)

# 5. Поиск лучшего результата
scores = model.similarity(query_embedding, chunk_embeddings)[0].tolist()
best_score = max(scores)
best_index = scores.index(best_score)
best_chunk = chunks[best_index]

print("\n--- Лучший результат ---")
print("Источник:", best_chunk["source"])
print("Chunk ID:", best_chunk["chunk_id"])
print("Текст:", best_chunk["text"])
print("Сходство:", round(best_score, 4))

# 6. Топ-3 результата
print("\n--- Топ-3 результата ---")
ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:3]
for rank, (idx, score) in enumerate(ranked, 1):
    c = chunks[idx]
    print(f"{rank}. [{c['source']}] {c['text']} (сходство: {round(score, 4)})")