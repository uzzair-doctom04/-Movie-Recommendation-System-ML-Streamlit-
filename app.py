import pickle

movies = pickle.load(open("movie_list.pkl","rb"))
cosine_sim = pickle.load(open("model.pkl","rb"))

titles = movies["title"].tolist()

def recommend(movie_name):
    movie_idx = movies[movies["title"] == movie_name].index[0]
    similarities = list(enumerate(cosine_sim[movie_idx]))
    sorted_movies = sorted(similarities, key=lambda x: x[1], reverse=True)
    recommended = [titles[i] for i, _ in sorted_movies[1:6]]
    return recommended

print("Movie Recommendation System")
print("Type a movie name and press Enter (e.g., Avatar)")

while True:
    movie_name = input("\nEnter movie: ")
    try:
        results = recommend(movie_name)
        print("\nRecommended Movies:")
        for r in results:
            print("⭐", r)
    except:
        print("Movie not found — check spelling or dataset!")