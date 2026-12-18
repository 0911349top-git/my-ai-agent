# Сборка векторной базы из чанков папка "chunks"
import json 
import os
from pathlib import Path 
from sentence_transformers import SentenceTransformer

# Модель
print("Загрузка модели...", flush=True)
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
print("Модель готова", flush=True)

chunks_dir = "chunks" 
store = [] 
chunk_id = 0


# Проходим по всем .txt-файлам в папке chunks 
for root, dirs, files in os.walk(chunks_dir): 
    for file in sorted(files): 
        if not file.endswith(".txt"): 
            continue
        
        path = os.path.join(root, file) 
        with open(path, "r", encoding="utf-8") as f: 
            text = f.read().strip()

        # Пропускаем пустые файлы 
        if not text: 
            continue

        # Эмбеддинг этого чанка 
        embedding = model.encode(text).tolist() # список чисел

        store.append({ 
            "chunk_id": chunk_id, 
            "source": os.path.basename(file).replace("_chunk_", "_").split("_")[0], # git / python 
            "file": file, 
            "text": text, 
            "embedding": embedding, 
            "length": len(text) }) 
        chunk_id += 1

print(f"Собрано {len(store)} чанков")

print(store[0]["source"])
print(store[0]["text"])
print(len(store[0]["embedding"]))

# Сохраняем базу 
with open("vector_store.json", "w", encoding="utf-8") as f: 
    json.dump(store, f, ensure_ascii=False, indent=2) 
    
print("База сохранена в vector_store.json")