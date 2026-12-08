from sentence_transformers import SentenceTransformer

# model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
model = SentenceTransformer("all-MiniLM-L6-v2") # модель поменьше — она в разы легче, а размерность та же, 384 только АНГЛИЙСКИЙ !
# text 1,2,3
#texts = [
#    "Как создать список в Python?", 
#    "Как работают списки Python?",  
#    "Какая сегодня погода?"         
#]

texts = [
    "How to create a list in Python?", 
    "How do Python lists work?",  
    "What's the weather like today?"         
]


embeddings = model.encode(texts)
similarities = model.similarity(embeddings, embeddings)

print(embeddings.shape)

print(similarities[0][1])
print(similarities[0][2])
print(similarities[1][2])
print(max(similarities[0][1], similarities[0][2], similarities[1][2]))