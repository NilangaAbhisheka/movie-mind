import  streamlit as st
import pickle

movies = pickle.load(open('movies_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
movies_list = movies['title'].values

st.header('Movie Minder - Movie Recommender')
select_value = st.selectbox("Select a Movie", movies_list)

def recommendation(movie):
    index = movies[movies['title']==movie].index[0]
    distance  = sorted(list(enumerate(similarity[index])), reverse=True ,
                   key=lambda vector: vector[1])
    recommended_movies = []
    for i in distance[1:6]:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

if st.button('Show Reccomendations'):
    recommendations = recommendation(select_value)
    col1, col2, col3, col4, col5, = st.columns(5)
    with col1:
        st.text(recommendations[0])
    with col2:
        st.text(recommendations[1])
    with col3:
        st.text(recommendations[2])
    with col4:
        st.text(recommendations[3])
    with col5:
        st.text(recommendations[4])
