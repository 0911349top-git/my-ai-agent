from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

text = "Python — язык программирования"
embedding = model.encode(text)

print(len(embedding))
print(embedding[:10])