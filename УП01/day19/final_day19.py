from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

chunks = [
    {"source": "python.txt", "chunk_id": 0, "text": "Списки Python создаются через квадратные скобки."},
    {"source": "git.txt", "chunk_id": 0, "text": "git commit сохраняет изменения в истории."},
    {"source": "pandas.txt", "chunk_id": 0, "text": "DataFrame используется для табличных данных."},
    {"source": "python.txt", "chunk_id": 0, "text": "Списки Python создаются через квадратные скобки."},
    {"source": "git.txt", "chunk_id": 0, "text": "git commit сохраняет изменения в истории."},
    {"source": "pandas.txt", "chunk_id": 0, "text": "DataFrame используется для табличных данных."},
    {"source": "python.txt", "chunk_id": 0, "text": "Списки Python создаются через квадратные скобки."},
    {"source": "git.txt", "chunk_id": 0, "text": "git commit сохраняет изменения в истории."},
    {"source": "pandas.txt", "chunk_id": 0, "text": "DataFrame используется для табличных данных."},
    {"source": "python.txt", "chunk_id": 0, "text": "Списки Python создаются через квадратные скобки."},
    {"source": "git.txt", "chunk_id": 0, "text": "git commit сохраняет изменения в истории."},
    {"source": "pandas.txt", "chunk_id": 0, "text": "DataFrame используется для табличных данных."}
]

texts = []
for chunk in chunks:
    texts.append(chunk["text"])

chunk_embeddings = model.encode(texts)

query = input("Введите вопрос: ")
query_embedding = model.encode(query)

scores = model.similarity(query_embedding, chunk_embeddings)[0].tolist()
best_score = max(scores)
best_index = scores.index(best_score)
best_chunk = chunks[best_index]

print("Источник:", best_chunk["source"])
print("Текст:", best_chunk["text"])
print("Сходство:", round(best_score, 4))