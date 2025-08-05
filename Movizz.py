import streamlit as st
import pickle
import pandas as pd
import requests

# Set page config
st.set_page_config(
    page_title="BingeBlitz - Movie Recommender",
    page_icon="🎞️",
    layout="wide"
)

# Custom dark CSS styling (Netflix vibes)
st.markdown("""
    <style>
    /* Smooth Netflix aesthetic + glass navbar + hover posters */

    body {
        background-color: #141414;
        color: white;
    }

    .stApp {
        background: linear-gradient(to bottom, #141414, #1c1c1c);
        color: white;
        font-family: 'Trebuchet MS', sans-serif;
    }

    h1 {
        color: #E50914;
        font-size: 60px;
        text-align: center;
        margin-bottom: 10px;
    }

    /* Navbar */
    .glass-navbar {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        height: 60px;
        background: rgba(20, 20, 20, 0.6);
        backdrop-filter: blur(10px);
        display: flex;
        align-items: center;
        padding: 0 20px;
        z-index: 1000;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }

    .glass-navbar h2 {
        color: #E50914;
        font-size: 24px;
        margin: 0;
        font-weight: bold;
    }

    .stSelectbox label {
        font-size: 18px;
        font-weight: bold;
        color: #f5f5f5;
    }

    .stSelectbox div[data-baseweb="select"] {
        background-color: #222;
        border-radius: 10px;
        padding: 5px;
        font-size: 14px;
        min-height: 40px;
    }

    .stButton>button {
        background-color: #E50914;
        color: white;
        border-radius: 8px;
        padding: 10px 20px;
        font-size: 16px;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        background-color: #B81D24;
        transform: scale(1.05);
    }

    .movie-title {
        font-size: 16px;
        font-weight: bold;
        text-align: center;
        color: white;
        margin-top: 8px;
    }

    .element-container:has(img) {
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border-radius: 10px;
        overflow: hidden;
    }

    .element-container:has(img):hover {
        transform: scale(1.05);
        box-shadow: 0 0 15px rgba(255, 255, 255, 0.2);
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
        display: none;
    }

    /* Add top padding to content (to avoid overlap with navbar) */
    .block-container {
        padding-top: 80px;
    }
    </style>

    <!-- HTML Navbar -->
    <div class='glass-navbar'>
        <h2>🎞️ BingeBlitz</h2>
    </div>
""", unsafe_allow_html=True)
mode = st.toggle("🌗 Light / Dark Mode", value=True)

if not mode:
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(to bottom, #f5f5f5, #e0e0e0);
            color: #141414;
        }

        .stSelectbox label, .movie-title {
            color: #141414 !important;
        }

        .stButton>button {
            background-color: #1c1c1c;
            color: white;
        }

        .stButton>button:hover {
            background-color: #444;
        }
        .element-container:has(img):hover {
    transform: scale(1.05);
    box-shadow: 0 10px 20px rgba(229, 9, 20, 0.4); /* Netflix red glow */
    border-radius: 10px;
}
         .stApp {
    background: linear-gradient(-45deg, #141414, #1c1c1c, #222, #141414);
    background-size: 400% 400%;
    animation: gradientMove 15s ease infinite;
}

@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
          h1 {
    animation: slideFadeIn 2s ease forwards;
    opacity: 0;
}

@keyframes slideFadeIn {
    from { transform: translateY(-30px); opacity: 0; }
    to { transform: translateY(0); opacity: 1; }
}
           .element-container {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(5px);
    padding: 10px;
    border-radius: 12px;
    transition: all 0.3s ease;
}
         .element-container:hover::after {
    content: attr(data-tooltip);
    position: absolute;
    bottom: 8px;
    left: 50%;
    transform: translateX(-50%);
    background: #000000cc;
    padding: 5px 10px;
    font-size: 12px;
    color: #fff;
    border-radius: 5px;
    white-space: nowrap;
}


        h1 {
            color: #B81D24;
        }
        </style>
    """, unsafe_allow_html=True)


# Movie poster fetcher from TMDB API
def fetch_poster(movie_id):
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=3cc398449c6d777508432808edcaa07b'
    response = requests.get(url)
    data = response.json()

    if 'poster_path' in data and data['poster_path']:
        return "https://image.tmdb.org/t/p/w500" + data['poster_path']
    else:
        return "https://via.placeholder.com/500x750?text=No+Image+Available"

# Recommendation logic
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    sorted_list = list(enumerate(similarity[movie_index]))
    sorted_list = sorted(sorted_list, reverse=True, key=lambda x: x[1])

    recommended_movies = []
    recommended_posters = []

    for i in sorted_list[1:6]:
        movie_id = movies.iloc[i[0]]['movie_id']
        try:
            poster = fetch_poster(movie_id)
        except:
            poster = "https://via.placeholder.com/500x750?text=No+Image"
        recommended_posters.append(poster)
        recommended_movies.append(movies.iloc[i[0]]['title'])

    return recommended_movies, recommended_posters

# Load pickled data
movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movie_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

# App Title
st.title("🎞️ BingeBlitz")

# Movie selector
Movie_name = st.selectbox("Select a movie you like 🎬", movies['title'].values)

# On button click, recommend
if st.button('Recommend'):
    names, posters = recommend(Movie_name)
    cols = st.columns(5)
    for i in range(len(names)):
        with cols[i % 5]:
            st.image(posters[i], use_container_width=True)
            st.markdown(f"<div class='movie-title'>{names[i]}</div>", unsafe_allow_html=True)
            