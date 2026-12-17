# cmd streamlit run app.py
import streamlit as st
import pickle
import joblib

# Task 6
st.title("Welcome to Movie Recommendation System!")
with open("Assignment20/movies.pkl", "rb") as movies:
    df_movies = pickle.load(movies)

similarity = joblib.load("Assignment20/similarity.joblib")

movies_option = df_movies['original_title'].values
movie_name = st.selectbox("Enter the movie name", movies_option)


def recommendation(title, top_no=5):
    title = title.lower()
    title_index = df_movies[df_movies['original_title'] == title].index
    recommendations = similarity[title_index[0]]
    movie_list_index = sorted(
        enumerate(recommendations), reverse=True, key=lambda x: x[1])[1:(top_no+1)]
    movie_list = []
    for i in movie_list_index:
        movie_list.append(df_movies.iloc[i[0]].original_title.title())
    return movie_list


if st.button("Recommend Movies"):
    movies_li = recommendation(movie_name, 5)
    st.write("Movies :")
    for m in movies_li:
        st.write(m)
