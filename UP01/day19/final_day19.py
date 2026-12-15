from sentence_transformers import SentenceTransformer

# === 3. Загрузить одну embedding-модель ===
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

# === 1. Загрузить минимум 10 чанков ===
# === 2. Сохранить source, chunk_id и text ===
chunks = [
    # --- Тема: Python ---
    {"source": "python.txt", "chunk_id": 0, "text": "Списки Python создаются через квадратные скобки."},
    {"source": "python.txt", "chunk_id": 1, "text": "Словарь в Python хранит пары ключ-значение."},
    {"source": "python.txt", "chunk_id": 2, "text": "Функция в Python определяется ключевым словом def."},
    {"source": "python.txt", "chunk_id": 3, "text": "Кортеж в Python — это неизменяемая коллекция."},

    # --- Тема: Git ---
    {"source": "git.txt", "chunk_id": 0, "text": "git commit сохраняет изменения в истории."},
    {"source": "git.txt", "chunk_id": 1, "text": "git branch создаёт новую ветку в репозитории."},
    {"source": "git.txt", "chunk_id": 2, "text": "git merge объединяет две ветки в одну."},
    {"source": "git.txt", "chunk_id": 3, "text": "git clone копирует удалённый репозиторий локально."},

    # --- Тема: Pandas ---
    {"source": "pandas.txt", "chunk_id": 0, "text": "DataFrame используется для табличных данных."},
    {"source": "pandas.txt", "chunk_id": 1, "text": "Series в pandas — это одномерный массив с индексами."},
    {"source": "pandas.txt", "chunk_id": 2, "text": "Функция read_csv читает данные из CSV-файла."},
    {"source": "pandas.txt", "chunk_id": 3, "text": "Метод groupby группирует строки по значению колонки."},
]

# === 4. Получить embeddings всех чанков ===
texts = [chunk["text"] for chunk in chunks]
chunk_embeddings = model.encode(texts)

# === 14. Повторить поиск минимум для трёх разных вопросов ===
NUM_QUESTIONS = 3

for i in range(NUM_QUESTIONS):
    print(f"\n{'=' * 50}")
    print(f"ВОПРОС №{i + 1}")
    print('=' * 50)

    # === 5. Получить вопрос через input() ===
    query = input("Введите вопрос: ")

    # === 6. Получить embedding вопроса ===
    query_embedding = model.encode(query)

    # === 7. Вычислить similarity вопроса со всеми чанками ===
    scores = model.similarity(query_embedding, chunk_embeddings)[0].tolist()

    # === 8. Найти лучший score ===
    best_score = max(scores)

    # === 9. Найти индекс лучшего результата ===
    best_index = scores.index(best_score)
    best_chunk = chunks[best_index]

    # === 10. Вывести source ===
    print("Источник:", best_chunk["source"])

    # === 11. Вывести chunk_id ===
    print("Chunk ID:", best_chunk["chunk_id"])

    # === 12. Вывести текст чанка ===
    print("Текст:", best_chunk["text"])

    # === 13. Вывести score с округлением ===
    print("Сходство:", round(best_score, 4))