# [] - список словарей, если нужен один - без квадратных скобок.
chunks =  [
    {
        "source": "python.txt",
        "chunk_id": 0,
        "text": "Списки Python создаются через квадратные скобки.",
        "embedding": [0.12, -0.08, 0.44]
    }
]

print("Источник информации : ", chunks[0]["source"])
print("Длина вектора : ", len(chunks[0]["embedding"]))