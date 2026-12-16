
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
movies = pd.read_csv(BASE_DIR / "movies.csv")

# Handle missing values
movies = movies.fillna("")

# Combine movie features
movies["combined_features"] = (
    movies["genre"] + " " +
    movies["genre"] + " " +
    movies["genre"] + " " +
    movies["description"]
)

# Convert text into numerical vectors
vectorizer = TfidfVectorizer(stop_words="english")
feature_matrix = vectorizer.fit_transform(
    movies["combined_features"]
)

# Calculate cosine similarity
similarity_matrix = cosine_similarity(feature_matrix)


def recommend_movies(movie_title, number_of_recommendations=5):

    # Find selected movie
    matching_movies = movies[
        movies["title"].str.lower() == movie_title.lower()
    ]

    if matching_movies.empty:
        return None

    movie_index = matching_movies.index[0]

    # Get similarity scores
    similarity_scores = list(
        enumerate(similarity_matrix[movie_index])
    )

    # Sort by similarity score
    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude selected movie
    similarity_scores = [
        item for item in similarity_scores
        if item[0] != movie_index
    ]

    # Get top recommendations
    top_movies = similarity_scores[:number_of_recommendations]

    recommendations = []

    for index, score in top_movies:
        recommendations.append({
            "title": movies.iloc[index]["title"],
            "genre": movies.iloc[index]["genre"],
            "similarity": round(score * 100, 2)
        })

    return recommendations


import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Application title
st.title("🎬 Movie Recommendation System")
st.write(
    "Discover movies similar to your favourite movies "
    "using Machine Learning."
)

st.divider()

# Movie selection
movie_list = movies["title"].tolist()

selected_movie = st.selectbox(
    "Select a movie you like:",
    movie_list
)

# Recommendation button
if st.button("Get Recommendations", type="primary"):

    recommendations = recommend_movies(selected_movie)

    if recommendations:
        st.subheader(
            f"Movies similar to {selected_movie}"
        )

        for i, movie in enumerate(recommendations, 1):
            with st.container(border=True):
                st.write(f"### {i}. {movie['title']}")
                st.write(f"Genre: {movie['genre']}")
                st.progress(movie["similarity"] / 100)
                st.caption(
                    f"Content similarity: {movie['similarity']}%"
                )
    else:
        st.error("No recommendations found.")
