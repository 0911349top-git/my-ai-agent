from sentence_transformers import SentenceTransformer

# Загружаем модель
model = SentenceTransformer("all-MiniLM-L6-v2")

# три чанка
# Эмбеддинги для чанков
#chunks = [
#    "Списки Python создаются с помощью квадратных скобок.",
#    "Git commit сохраняет изменения в истории.",
#    "DataFrame — основная таблица Pandas."
#]

chunks= [
    "Python lists are created using square brackets.",
    "Git commit saves changes in the history.",
    "DataFrame - is the main table in Pandas."
]

# Получаем embeddings для всех трёх чанков одной командой
chunk_embeddings = model.encode(chunks)

#Вектор вопроса query = "Как создать список?"
query = "How to create a list?"
query_embedding = model.encode(query)

# Сравниваем вопрос со всеми чанками
scores = model.similarity(query_embedding, chunk_embeddings)
print(scores)

# Преобразование результата в обычный список
scores_list = scores[0].tolist()
print(scores_list)

# Ищем максимальный score
best_score = max(scores_list)
best_index = scores_list.index(best_score)

print("Лучший индекс:", best_index)
print("Лучший чанк:", chunks[best_index])
print("Сходство:", best_score)