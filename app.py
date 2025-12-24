import streamlit as st
from recommender import recommend
from utils import fetch_poster

st.set_page_config(page_title="Movie Recommender 🎬", layout="wide")

st.title("🎥 Movie Recommender System")
st.write("Find movies similar to your favorite one!")

movie_name = st.text_input("Enter a movie name")

if st.button("Recommend"):
    recommendations = recommend(movie_name)

    if not recommendations:
        st.error("Movie not found")
    else:
        cols = st.columns(5)
        for col, movie in zip(cols, recommendations):
            poster = fetch_poster(movie)
            with col:
                if poster:
                    st.image(poster)
                st.caption(movie)
