import streamlit as st
import pandas as pd
import requests
import pickle

with open('movie_data.pkl', 'rb') as file:
    movies, cosine_sim = pickle.load(file)


def get_recommendations(title, cosine_sim = cosine_sim):
    index = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[index]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:11]  # Get top 10 similar movies
    movie_indices = [i[0] for i in sim_scores]
    return movies[['title', 'movie_id']].iloc[movie_indices]


# ...existing code...

def fetch_poster(movie_id):
    api_key = 'd9ccd81ce6a4db973076b96f48760416'  # Replace with your actual TMDb API key
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    response = requests.get(url)
    data = response.json()
    poster_path = data.get('poster_path')
    full_path = f"https://image.tmdb.org/t/p/w500{poster_path}"
    return full_path
    
st.title('Movie Recommender System')
selected_movie = st.selectbox("select a movie:", movies['title'].values)

if st.button('Recommend'):
    recommendations = get_recommendations(selected_movie)
    st.write('Top 10 Recommended movies :')
    
    # creating a 2x5 grid layout
    for i in range(0, 10, 5): # loop over(2 rows 5 movies each)
        cols = st.columns(5)  # create 5 columns for each row
        for col, j in zip(cols, range(i, i+5)): # zip columns with movie indices
            if j < len(recommendations):
                movie_title = recommendations.iloc[j]['title']
                movie_id = recommendations.iloc[j]['movie_id']
                poster_url = fetch_poster(movie_id)
                with col:
                    st.image(poster_url, width=130)
                    st.write(movie_title)
                
                    

        