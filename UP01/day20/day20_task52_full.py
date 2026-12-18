import json
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

with open("vector_store.json", "r", encoding="utf-8") as file:
    store = json.load(file)

query = input("Введите вопрос: ").strip()

if query == "":
    print("Пустой вопрос")
else:
    query_embedding = model.encode(query)
    embeddings = []

    for item in store:
        embeddings.append(item["embedding"])

    scores = model.similarity(query_embedding, embeddings)[0].tolist()

    results = []
    for i in range(len(store)):
        results.append({
            "source": store[i]["source"],
            "chunk_id": store[i]["chunk_id"],
            "text": store[i]["text"],
            "score": scores[i]
        })

    results = sorted(results, key=lambda item: item["score"], reverse=True)

    for number, result in enumerate(results[:3], start=1):
        print("\nМесто:", number)
        print("Источник:", result["source"])
        print("Чанк:", result["chunk_id"])
        print("Score:", round(result["score"], 4))
        print("Текст:", result["text"])