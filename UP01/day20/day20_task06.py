import json

test_store = [
    {
        "source": "python.txt",
        "chunk_id": 0,
        "text": "Списки Python создаются через квадратные скобки.",
        "embedding": [0.12, -0.08, 0.44]
    },
    {
        "source": "git.txt",
        "chunk_id": 0,
        "text": "Git commit сохраняет изменения в истории.",
        "embedding": [0.05, 0.21, -0.13]
    }
]

# Сохраняем test_store.json
with open("test_store.json", "w", encoding="utf-8") as file:
    json.dump(test_store, file, ensure_ascii=False, indent=2)

print("Сохранено записей:", len(test_store))
print("Файл: test_store.json")

# Загружаем хранилище
with open("test_store.json", "r", encoding="utf-8") as file:
    store = json.load(file)

print("Записей:", len(store))