from sklearn.metrics.pairwise import cosine_similarity

vector_a = [[0.2, 0.8, -0.1, 0.5, 1.2]]

score_aa = cosine_similarity(vector_a, vector_a)

print(score_aa[0][0])