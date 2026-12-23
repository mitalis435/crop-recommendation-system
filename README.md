# Crop Recommendation System

A machine learning web application built with **Python**, **scikit-learn**, and **Streamlit** that recommends the most suitable crop based on soil nutrients (`N`, `P`, `K`, `pH`) and climate conditions, featuring live location-based weather fetching via the **Open-Meteo API**.

**Live Demo:** [crop-recommendation-system-mitali.streamlit.app](https://crop-recommendation-system-mitali.streamlit.app)

---

## Features
- **ML-Based Crop Prediction:** Predicts optimal crops from Nitrogen (`N`), Phosphorus (`P`), Potassium (`K`), soil `pH`, temperature, humidity, and rainfall using a trained `scikit-learn` model (`model.pkl`).
- **Live Weather Integration:** Fetches real-time temperature (`temperature_2m`) and relative humidity (`relative_humidity_2m`) for any location using the free, keyless [Open-Meteo](https://open-meteo.com/) Geocoding and Forecast APIs.
- **Manual Rainfall Override:** Auto-fills live temperature and humidity while letting users manually enter seasonal rainfall so predictions reflect local growing conditions.
- **Caching & State Persistence:** Uses `@st.cache_data`, `@st.cache_resource`, and `st.session_state` to keep API calls fast and preserve user inputs across reruns.

---

## Tech Stack
- **Language:** Python 3.14.6
- **Web Framework:** Streamlit
- **Machine Learning & Data:** `scikit-learn==1.9.0`, `numpy==2.4.6`, `joblib==1.5.3`, Pandas, Matplotlib, Seaborn
- **Weather API:** Open-Meteo (`requests`)
- **Deployment:** GitHub & Streamlit Community Cloud

---

## Project Structure
```text
crop-recommendation-system/
├── app.py              # Streamlit web application & Open-Meteo integration
├── model.pkl           # Trained scikit-learn model (saved with joblib)
├── requirements.txt    # Pinned Python dependencies
└── README.md           # Project documentation