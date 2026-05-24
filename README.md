# 🎬 Movie Recommender System

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-red.svg)
![API](https://img.shields.io/badge/API-TMDB-green.svg)

## 📌 Project Overview
An end-to-end Machine Learning web application that recommends the top 5 similar movies based on a user's selection. This project utilizes a **Content-Based Filtering** approach, extracting features from movie metadata (genres, keywords, cast, crew, and overview) to calculate similarities between films. 

The application features a responsive UI built with Streamlit and dynamically fetches high-quality movie posters using the **TMDB API**.

---

## ✨ Features
* **Intelligent Recommendations:** Suggests 5 highly relevant movies using Cosine Similarity.
* **Dynamic Poster Fetching:** Integrates with the TMDB API to display official movie posters in real-time.
* **Clean UI:** Intuitive user interface built completely in Python using Streamlit.
* **Efficient NLP Processing:** Implements stemming and stop-word removal for accurate text vectorization.

---

## 🛠️ Tech Stack & Architecture
* **Language:** Python
* **Data Manipulation:** Pandas, NumPy
* **Natural Language Processing:** NLTK (PorterStemmer)
* **Machine Learning:** Scikit-Learn (`CountVectorizer`, `cosine_similarity`)
* **Model Serialization:** Joblib
* **Web Framework:** Streamlit
* **API Integration:** Requests module for TMDB API

### 🧠 How It Works (The ML Pipeline)
1. **Data Preprocessing:** Merged TMDB 5000 Movies and Credits datasets. Extracted the top 3 cast members, director, genres, and keywords.
2. **Text Cleaning:** Removed spaces between entities (e.g., "Sam Mendes" to "SamMendes") to prevent model confusion and created a unified `tags` feature.
3. **NLP (Stemming):** Applied the Porter Stemmer to reduce words to their root forms (e.g., "dancing" -> "danc").
4. **Vectorization:** Converted the text tags into mathematical vectors using the **Bag of Words** technique (`max_features=5000`), ignoring English stop words.
5. **Similarity Calculation:** Computed the **Cosine Similarity** matrix to find the mathematical angle/distance between different movie vectors.

---

## 🚀 Installation & Setup

Follow these steps to run this project on your local machine:

**1. Clone the repository**
```bash
git clone [https://github.com/](https://github.com/)RafayTheAIEngineer/Movie_Recommender_System.git
cd Movie_Recommender_System
```

## 2. Install dependencies
Make sure you have Python installed. Then, run:
```bash
pip install streamlit pandas scikit-learn requests joblib nltk
```

## 3. Set up the TMDB API
- Create an account on TMDB.
- Generate your API key from the account settings.
- Open app.py and replace the placeholder API key with your actual key:
- api_key = 'YOUR_API_KEY_HERE'

## 4. Generate Model Files
If movie_dict.pkl and similarity.pkl are not in the repo, run the Jupyter Notebook (Movie_Recommender.ipynb) to train the model and export these files using joblib.

## 5. Run the Streamlit App
```bash
streamlit run app.py
```

## 🌐 Live Demo
[Streamlit App link](https://rafay-movie-recommender.streamlit.app/)

---

## 👨‍💻 Let's Connect
If you found this project interesting or have any feedback, feel free to connect with me!

LinkedIn: [LinkedIn Profile URL](www.linkedin.com/in/abdulrafay-aiengineer)

GitHub: [GitHub Profile URL](https://github.com/RafayTheAIEngineer)