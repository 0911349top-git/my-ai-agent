from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Создаем структуру с source, chunk_id и text
chunks = [
    {
        "source": "python.txt",
        "chunk_id": 0,
        "text": "Python lists are created using square brackets."
    },
    {
        "source": "git.txt",
        "chunk_id": 1,
        "text": "Git commit saves changes in the history."
    },
    {
        "source": "pandas.txt",
        "chunk_id": 2,
        "text": "DataFrame is the main table in Pandas."
    }
]

# Собираем отдельный список только с текстами для модели
texts = []
for chunk in chunks:
    texts.append(chunk["text"])

# 4. Кодируем все тексты разом
embeddings = model.encode(texts)

# Добавляем embedding в словарь
for i in range(len(chunks)):
    chunks[i]["embedding"] = embeddings[i].tolist()

# ПРОВЕРКА: Поиск по смыслу
query = "How to create a list?"
query_embedding = model.encode(query)

# Сравниваем вектор вопроса со всеми векторами чанков
scores = model.similarity(query_embedding, embeddings)
scores_list = scores[0].tolist()

# Ищем самый высокий балл
best_score = max(scores_list)
best_index = scores_list.index(best_score)

# Извлекаем лучший чанк и выводим его метаданные
best_chunk = chunks[best_index]

print(f"Лучший текст:  {best_chunk['text']}")
print(f"Источник:      {best_chunk['source']}")
print(f"ID чанка:      {best_chunk['chunk_id']}")
print(f"Сходство:      {best_score:.4f}")