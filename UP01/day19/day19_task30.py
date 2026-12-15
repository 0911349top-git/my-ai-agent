from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

# 9 чанков по 3 темам (по 3 на каждую)
chunks = [
    # --- Тема: Python ---
    {"source": "python.txt", "chunk_id": 0, "text": "Списки Python создаются через квадратные скобки."},
    {"source": "python.txt", "chunk_id": 1, "text": "Словарь в Python хранит пары ключ-значение."},
    {"source": "python.txt", "chunk_id": 2, "text": "Функция в Python определяется ключевым словом def."},

    # --- Тема: Git ---
    {"source": "git.txt", "chunk_id": 0, "text": "git commit сохраняет изменения в истории."},
    {"source": "git.txt", "chunk_id": 1, "text": "git branch создаёт новую ветку в репозитории."},
    {"source": "git.txt", "chunk_id": 2, "text": "git merge объединяет две ветки в одну."},

    # --- Тема: Pandas ---
    {"source": "pandas.txt", "chunk_id": 0, "text": "DataFrame используется для табличных данных."},
    {"source": "pandas.txt", "chunk_id": 1, "text": "Series в pandas — это одномерный массив с индексами."},
    {"source": "pandas.txt", "chunk_id": 2, "text": "Функция read_csv читает данные из CSV-файла."},
]

# Кодируем все чанки в эмбеддинги
texts = [chunk["text"] for chunk in chunks]
chunk_embeddings = model.encode(texts)

# Получаем вопрос от пользователя
query = input("Введите вопрос: ")
query_embedding = model.encode(query)

# Ищем лучший результат
scores = model.similarity(query_embedding, chunk_embeddings)[0].tolist()
best_score = max(scores)
best_index = scores.index(best_score)
best_chunk = chunks[best_index]

print("\n--- Лучший результат ---")
print("Источник:", best_chunk["source"])
print("Chunk ID:", best_chunk["chunk_id"])
print("Текст:", best_chunk["text"])
print("Сходство:", round(best_score, 4))

# Бонус: топ-3 результата
print("\n--- Топ-3 результата ---")
ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:3]
for rank, (idx, score) in enumerate(ranked, 1):
    c = chunks[idx]
    print(f"{rank}. [{c['source']}] {c['text']} (сходство: {round(score, 4)})")