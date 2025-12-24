import pickle
from sklearn.metrics.pairwise import cosine_similarity

movies = pickle.load(open("models/movies.pkl", "rb"))
vectors = pickle.load(open("models/vectors.pkl", "rb"))

similarity = cosine_similarity(vectors)
