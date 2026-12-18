from sentence_transformers import SentenceTransformer

# Модель
print("Загрузка модели...", flush=True)
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
print("Модель готова", flush=True)

query = input("Введите вопрос: ").strip()

if query == "":
    print("Вопрос не должен быть пустым")
    sys.exit(1)  # ✅ Останавливаем программу

query_embedding = model.encode(query) 
    
print(query)
print(len(query_embedding))