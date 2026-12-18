import json
from sentence_transformers import SentenceTransformer

# Загружаем базу векторов и проверяем её
with open("vector_store.json", "r", encoding="utf-8") as f:
    store = json.load(f)

if not store:
    print("База пуста — сначала запустите build_store.py")
else:
    # Загружаем модель
    print("Загрузка модели...", flush=True)
    model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    print("Модель готова", flush=True)

    # Вопрос пользователя
    query = input("Введите вопрос: ").strip()

    if query == "":
        print("Пустой вопрос")
    else:
        # Кодируем вопрос и достаём эмбеддинги чанков
        query_embedding = model.encode(query)
        embeddings = [item["embedding"] for item in store]

        # Считаем косинусное сходство со всеми чанками
        scores = model.similarity(query_embedding, embeddings)[0].tolist()

        # Собираем результаты и сортируем по убыванию
        results = []
        for i, item in enumerate(store):
            results.append({
                "source": item["source"],
                "chunk_id": item["chunk_id"],
                "text": item["text"],
                "score": scores[i]
            })

        results.sort(key=lambda r: r["score"], reverse=True)

        # Фильтруем по порогу и берём топ-5
        threshold = 0.55
        top_k = 5
        filtered = [r for r in results if r["score"] >= threshold][:top_k]

        if not filtered:
            print(f"Подходящий фрагмент не найден (максимальный score: {round(results[0]['score'], 4)})")
        else:
            for number, result in enumerate(filtered, start=1):
                print("\nМесто:", number)
                print("Источник:", result["source"])
                print("Чанк:", result["chunk_id"])
                print("Score:", round(result["score"], 4))
                print("Текст:", result["text"])

