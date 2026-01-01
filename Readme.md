# 🎞️ FilmFinder - Movie Recommender

FilmFinder is a **movie recommendation system** built with **Machine Learning** and an interactive **Streamlit** UI.  
It suggests movies similar to the one you like using **cosine similarity** on textual features such as genres, cast, crew, keywords, and overview.  
The app comes with a sleek design and even fetches movie posters via the TMDB API.

---

## ✨ Features
- 🔍 **Content-based filtering** using cosine similarity  
- 📦 **Pickle files** for saving preprocessed data and similarity matrix  
- 🎨 **Streamlit UI** with dark/light mode toggle and custom CSS styling  
- 🎬 **Movie posters** fetched dynamically from TMDB API  
- ⚡ Instant recommendations for any movie in the dataset  

---

## 🛠️ Tech Stack
- **Python** (NumPy, Pandas, Scikit-learn, NLTK)  
- **Streamlit** for interactive UI  
- **Pickle** for model persistence  
- **TMDB API** for fetching posters  

---

## 📂 Project Structure
├── tmdb_5000_movies.csv       # Movie dataset
├── tmdb_5000_credits.csv      # Credits dataset
├── movie_dict.pkl             # Pickled movie dictionary
├── similarity.pkl             # Pickled similarity matrix
├── app.py                     # Streamlit app (main file)
└── README.md                  # Project documentation

Code

---

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/utkarshhh16/FilmFinder.git
   cd FilmFinder
**Install dependencies:**

bash
pip install -r requirements.txt
Run the Streamlit app:

bash
streamlit run app.py
Open the app in your browser at:

**Code**
http://localhost:8501