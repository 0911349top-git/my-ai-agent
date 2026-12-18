import json
from sentence_transformers import SentenceTransformer

# Загружаем базу векторов
with open("vector_store.json", "r", encoding="utf-8") as f:
    store = json.load(f)

selected_source = "python"

filtered_store = [
    item for item in store
    if item["source"] == selected_source
]

if not filtered_store:
    print(f"Чанки для источника '{selected_source}' не найдены.")
else:
    print("Загрузка модели...", flush=True)
    model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    print("Модель готова", flush=True)

    query = input("Введите вопрос: ").strip()

    if not query:
        print("Пустой вопрос")
    else:
        query_embedding = model.encode(query)

        # Берём эмбеддинги только отфильтрованных чанков
        embeddings = [item["embedding"] for item in filtered_store]

        scores = model.similarity(query_embedding, embeddings)[0].tolist()

        results = []
        # Перебираем только отфильтрованные чанки
        for i, item in enumerate(filtered_store):
            results.append({
                "source": item["source"],
                "chunk_id": item["chunk_id"],
                "text": item["text"],
                "score": scores[i]
            })

        results.sort(key=lambda r: r["score"], reverse=True)

        threshold = 0.35
        top_k = 5
        filtered = [r for r in results if r["score"] >= threshold][:top_k]

        if not filtered:
            print(
                f"Подходящий фрагмент не найден "
                f"(максимальный score: {round(results[0]['score'], 4)})"
            )
        else:
            for number, result in enumerate(filtered, start=1):
                print("\nМесто:", number)
                print("Источник:", result["source"])
                print("Чанк:", result["chunk_id"])
                print("Score:", round(result["score"], 4))
                print("Текст:", result["text"])