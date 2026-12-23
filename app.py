import joblib
import requests
import streamlit as st

st.set_page_config(page_title="Crop Recommendation System", layout="centered")


@st.cache_resource
def load_model():
    return joblib.load("model.pkl")


@st.cache_data(ttl=900)
def fetch_weather(location: str) -> dict:
    geo_resp = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": location, "count": 1, "language": "en", "format": "json"},
        timeout=10,
    )
    geo_resp.raise_for_status()
    results = geo_resp.json().get("results") or []
    if not results:
        raise ValueError(f"Could not find location '{location}'.")

    place = results[0]
    weather_resp = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "current": "temperature_2m,relative_humidity_2m",
        },
        timeout=10,
    )
    weather_resp.raise_for_status()
    current = weather_resp.json()["current"]

    label = ", ".join(
        part for part in [place.get("name"), place.get("admin1"), place.get("country")] if part
    )
    return {
        "label": label,
        "temp": float(current["temperature_2m"]),
        "humidity": float(current["relative_humidity_2m"]),
    }


model = load_model()

st.title("Crop Recommendation System")

# Initialize defaults once so Streamlit reruns preserve fetched/edited values
st.session_state.setdefault("temp", 21.0)
st.session_state.setdefault("humidity", 82.0)
st.session_state.setdefault("weather_label", "")

# --- Live Weather Section ---
col_loc, col_btn = st.columns([3, 1])
with col_loc:
    city = st.text_input("Location (city, town, or district)", value="Jamshedpur")
with col_btn:
    st.write("")
    st.write("")
    fetch_clicked = st.button("Fetch Weather")

if fetch_clicked and city.strip():
    try:
        weather = fetch_weather(city.strip())
        st.session_state.temp = weather["temp"]
        st.session_state.humidity = weather["humidity"]
        st.session_state.weather_label = weather["label"]
        st.success(f"Updated weather from {weather['label']}")
    except Exception as exc:
        st.warning(f"Weather fetch failed: {exc}")

if st.session_state.weather_label:
    st.caption(f"Live source: Open-Meteo ({st.session_state.weather_label})")

# --- Soil & Climate Inputs ---
n = st.number_input("Nitrogen (N)", value=90.0)
p = st.number_input("Phosphorus (P)", value=42.0)
k = st.number_input("Potassium (K)", value=43.0)
temp = st.number_input("Temperature (°C)", key="temp")
humidity = st.number_input("Humidity (%)", key="humidity")
ph = st.number_input("pH", value=6.5)
rainfall = st.number_input(
    "Rainfall (mm — seasonal/monthly average)",
    value=200.0,
    help="Live APIs return current rain, not seasonal totals, so keep this editable.",
)

if st.button("Predict Crop"):
    prediction = model.predict([[n, p, k, temp, humidity, ph, rainfall]])[0]
    st.success(f"Recommended Crop: {prediction}")