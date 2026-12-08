# from sentence_transformers import SentenceTransformer
# model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
from sklearn.metrics.pairwise import cosine_similarity

vector_a = [[0.2, 0.8, -0.1, 0.5, 1.2]]
vector_b = [[0.3, 0.9, -0.2, 0.6, 1.1]]
vector_c = [[1.3, -0.9, 0.2, -0.6, 0.0]]

score_ab = cosine_similarity(vector_a, vector_b)
score_ac = cosine_similarity(vector_a, vector_c)
score_bc = cosine_similarity(vector_b, vector_c)

print(score_ab[0][0])
print(score_ac[0][0])
print(score_bc[0][0])