# Проверьте, что длина embeddings одинакова.
# для vector_store.json
import json

with open("vector_store.json", "r", encoding="utf-8") as f:
    store = json.load(f)

lengths = {len(item["embedding"]) for item in store}
print("Количество записей:", len(store))
print("Уникальные длины эмбеддингов:", lengths)

assert len(lengths) == 1, "Эмбеддинги разной длины!"
print("Проверка пройдена: длина всех эмбеддингов =", lengths.pop())