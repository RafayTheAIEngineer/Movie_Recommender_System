import streamlit as st
import joblib 
import pandas as pd 
import requests

# set page configuration 
st.set_page_config('🎥 Movie Recommender system')


# function to fetch poster
def fetch_poster(movie_id):
    # My api key
    api_key = 'a4aaf91ad8c642a845a6b62ad9bb997f'
    # url
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US'

    # Sending requests to the API and converting the response to JSON
    data = requests.get(url).json()

    # get poster path
    poster_path = data['poster_path']

    # Create a full link using the base URL of TMBD's image server
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path

    return full_path



# load model 
movies_dict = joblib.load('movie_dict.pkl')
movies = pd.DataFrame(movies_dict) # Converting the dictionary back to a Pandas dataframe

similarity = joblib.load('similarity.pkl')


# recommender Function
def recommend(movie):
    # finding the index of a movie in a dataframe by giving its name
    movie_index = movies[movies['title'] == movie].index[0]

    # Extracting the full array (distances) of that index from the similarity matrix
    distances = similarity[movie_index]

    # 3. Enumerate (keep the index number) and sort it.
    # key=lambda x: x[1] means sort based on the score (which is the second number).
    # reverse=True means those with the highest similarity come up.
    # 1:6 is taken because the movie itself is at index 0.
    movie_list = sorted(list(enumerate(distances)), reverse=True, key= lambda x : x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movie_list:
        # fetch movie id 
        movie_id = movies.iloc[i[0]].movie_id

        # append name and poster
        # ie[0] contains the index of the movie, getting its title from loc
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# NOTE : Streamlit UI Design Start here

# title 
st.title('🚀 Movies Recommender System')

# dropdown menu
selected_movie_name = st.selectbox('Select Your favourite Movies:', options= movies['title'].values)


# Recommend button and output 
if st.button('Recommend'):

    # receive both name and postres from function 
    names, postres = recommend(selected_movie_name)

    # display movies on UI
    st.markdown('### Recommendations For You:')
    
    # create five columns 
    col_1, col_2, col_3, col_4, col_5 = st.columns(5)

    # Displaying a movie name and its poster in each column

    with col_1:
        st.text(names[0])
        st.image(postres[0])

    with col_2:
        st.text(names[1])
        st.image(postres[1])

    with col_3:
        st.text(names[2])
        st.image(postres[2])

    with col_4:
        st.text(names[3])
        st.image(postres[3])

    with col_5:
        st.text(names[4])
        st.image(postres[4])



# Footer Section (Powered by Rafay)
st.write("---")
st.caption("© 2026 | Developed by Rafay")