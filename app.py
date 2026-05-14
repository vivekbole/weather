import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# ── Page Config ──
st.set_page_config(page_title="Nimbus", page_icon="🌤️", layout="wide", initial_sidebar_state="collapsed")

# ── Your API Key ──
API_KEY = "1541e6f0b3698f827f872c76a59e2e8f"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# ── Custom CSS ──
st.markdown("""
    <style>
        .main { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
        .weather-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
            text-align: center;
        }
        .stat-card {
            background: rgba(255, 255, 255, 0.97);
            color: #1b1b1b;
            padding: 24px 22px;
            border-radius: 24px;
            box-shadow: 0 18px 35px rgba(5, 10, 25, 0.08);
            border-left: 6px solid #667eea;
            min-height: 165px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        .stat-card h4 { margin: 0 0 10px 0; color: #444; font-size: 1rem; }
        .stat-card .stat-value { font-size: 2.4rem; font-weight: 700; margin-bottom: 12px; }
        .stat-card .stat-delta {
            display: inline-block;
            background: #e6f7f2;
            color: #0a7f61;
            padding: 8px 14px;
            border-radius: 999px;
            font-size: 0.95rem;
        }
        .info-section {
            background: rgba(255, 255, 255, 0.95);
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            margin: 10px 0;
            color: #222 !important;
        }
        .info-section h3 { color: #667eea !important; }
        .info-section p { color: #333 !important; }
        .mood-card {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
            margin: 10px 0;
            font-size: 1.2em;
            font-weight: 500;
        }
        .outfit-card {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
            margin: 10px 0;
            font-size: 1.2em;
            font-weight: 500;
        }
        .header-text { color: white; text-align: center; font-weight: bold; margin-bottom: 30px; }
        h1 { color: white; text-align: center; font-size: 3.5em; margin-bottom: 10px; }
        h2 { color: #667eea; }
        .condition-text { font-size: 2.5em; font-weight: bold; color: #667eea; margin: 20px 0; }
        .city-name { font-size: 2em; font-weight: bold; color: white; }
    </style>
""", unsafe_allow_html=True)

# ── Weather Emoji ──
def get_emoji(condition):
    condition = condition.lower()
    if "clear" in condition:
        return "☀️"
    elif "cloud" in condition:
        return "☁️"
    elif "rain" in condition:
        return "🌧️"
    elif "thunder" in condition:
        return "⛈️"
    elif "snow" in condition:
        return "❄️"
    elif "mist" in condition or "fog" in condition:
        return "🌫️"
    else:
        return "🌤️"

# ── Mood & Outfit Suggester ──
def get_mood_and_outfit(temp, condition):
    condition = condition.lower()

    # Mood
    if "clear" in condition or "sunny" in condition:
        mood = "😄 Great mood day! Perfect for outdoor activities."
    elif "cloud" in condition:
        mood = "😐 Neutral day. Good for a walk or some work."
    elif "rain" in condition:
        mood = "☕ Cozy vibes! Perfect for chai, music & Netflix."
    elif "thunder" in condition:
        mood = "😮 Stay indoors! Great time to read or code."
    elif "snow" in condition:
        mood = "🤩 Magical day! Go enjoy the snow."
    elif "mist" in condition or "fog" in condition:
        mood = "😌 Calm and mysterious. Great for deep thinking."
    else:
        mood = "🙂 Decent day. Make the most of it!"

    # Outfit
    if temp >= 35:
        outfit = "🥵 Very Hot — Wear minimal light clothes, cotton preferred. Stay hydrated!"
    elif temp >= 28:
        outfit = "😎 Hot — Light t-shirt and shorts. Carry a water bottle."
    elif temp >= 22:
        outfit = "🙂 Warm — Casual wear, t-shirt is fine."
    elif temp >= 15:
        outfit = "🧥 Mild — Light jacket or full sleeves recommended."
    elif temp >= 8:
        outfit = "🧣 Cool — Wear a jacket and carry a scarf."
    else:
        outfit = "🥶 Cold — Heavy woolen clothes, gloves & cap recommended."

    return mood, outfit

# ── Fetch Weather ──
def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    return response.json()

# ── UI ──
st.markdown("<h1>🌤️ Nimbus</h1>", unsafe_allow_html=True)
st.markdown("<p class='header-text'>Real-time weather for any city in the world</p>", unsafe_allow_html=True)

# ── Search Bar ──
center_col1, center_col2, center_col3 = st.columns([1, 3, 1])
with center_col2:
    st.markdown("### 🔍 Enter City Name")
    input_col, button_col = st.columns([4, 1])
    with input_col:
        city = st.text_input("Enter City Name", placeholder="e.g. Mumbai, London, Tokyo", label_visibility="collapsed")
    with button_col:
        search_btn = st.button("🔎 Search", use_container_width=True)

# ✅ FIX: Only runs when Search button is clicked
if search_btn:
    if city.strip() == "":
        st.warning("⚠️ Please enter a city name.")
    else:
        data = get_weather(city)

        if data.get("cod") != 200:
            st.error("❌ City not found! Please check the spelling.")
        else:
            # Extract data
            temp        = data["main"]["temp"]
            feels_like  = data["main"]["feels_like"]
            temp_max    = data["main"]["temp_max"]
            temp_min    = data["main"]["temp_min"]
            humidity    = data["main"]["humidity"]
            pressure    = data["main"]["pressure"]
            wind_speed  = data["wind"]["speed"]
            wind_deg    = data["wind"].get("deg", "N/A")
            condition   = data["weather"][0]["description"].title()
            country     = data["sys"]["country"]
            emoji       = get_emoji(condition)
            sunrise     = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M")
            sunset      = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M")
            mood, outfit = get_mood_and_outfit(temp, condition)

            # ── Main Weather Card ──
            st.markdown(f"""
                <div class='weather-card'>
                    <div class='city-name'>{city.title()}, {country}</div>
                    <div class='condition-text'>{emoji} {condition}</div>
                    <div style='font-size: 4em; font-weight: bold; margin: 20px 0;'>{temp}°C</div>
                    <div style='font-size: 1.2em; opacity: 0.9;'>Feels like {feels_like}°C</div>
                </div>
            """, unsafe_allow_html=True)

            st.markdown("---")

            # ── Key Metrics ──
            st.markdown("### 📊 Current Conditions")
            metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

            with metric_col1:
                st.markdown(f"""
                    <div class='stat-card'>
                        <h4>🌡️ Temperature</h4>
                        <div class='stat-value'>{temp}°C</div>
                        <div class='stat-delta'>Max: {temp_max}°C</div>
                    </div>
                """, unsafe_allow_html=True)
            with metric_col2:
                st.markdown(f"""
                    <div class='stat-card'>
                        <h4>💧 Humidity</h4>
                        <div class='stat-value'>{humidity}%</div>
                        <div class='stat-delta'>Pressure: {pressure} hPa</div>
                    </div>
                """, unsafe_allow_html=True)
            with metric_col3:
                st.markdown(f"""
                    <div class='stat-card'>
                        <h4>🌬️ Wind Speed</h4>
                        <div class='stat-value'>{wind_speed} m/s</div>
                        <div class='stat-delta'>Direction: {wind_deg}°</div>
                    </div>
                """, unsafe_allow_html=True)
            with metric_col4:
                st.markdown(f"""
                    <div class='stat-card'>
                        <h4>📉 Min Temp</h4>
                        <div class='stat-value'>{temp_min}°C</div>
                        <div class='stat-delta'>Feels: {feels_like}°C</div>
                    </div>
                """, unsafe_allow_html=True)

            st.markdown("---")

            # ── Mood & Outfit ──
            st.markdown("### 🎭 Today's Vibe & Outfit")
            vibe_col, outfit_col = st.columns(2)

            with vibe_col:
                st.markdown(f"""
                    <div class='mood-card'>
                        <strong>🎭 Today's Vibe</strong><br><br>
                        {mood}
                    </div>
                """, unsafe_allow_html=True)

            with outfit_col:
                st.markdown(f"""
                    <div class='outfit-card'>
                        <strong>👗 Outfit Suggestion</strong><br><br>
                        {outfit}
                    </div>
                """, unsafe_allow_html=True)

            st.markdown("---")

            # ── Additional Details ──
            st.markdown("### 📋 Additional Details")
            detail_col1, detail_col2 = st.columns(2)

            with detail_col1:
                st.markdown(f"""
                    <div class='info-section'>
                        <h3>🌅 Sun Activity</h3>
                        <p><strong>Sunrise:</strong> {sunrise}</p>
                        <p><strong>Sunset:</strong> {sunset}</p>
                    </div>
                """, unsafe_allow_html=True)

            with detail_col2:
                st.markdown(f"""
                    <div class='info-section'>
                        <h3>🌡️ Temperature Range</h3>
                        <p><strong>Max:</strong> {temp_max}°C</p>
                        <p><strong>Min:</strong> {temp_min}°C</p>
                        <p><strong>Difference:</strong> {round(temp_max - temp_min, 1)}°C</p>
                    </div>
                """, unsafe_allow_html=True)

            # ── Visual Metrics ──
            st.markdown("---")
            st.markdown("### 📈 Visual Metrics")

            chart_data = pd.DataFrame(
                {"Value": [humidity, pressure, wind_speed, temp]},
                index=["Humidity (%)", "Pressure (hPa)", "Wind Speed (m/s)", "Temperature (°C)"]
            )
            st.bar_chart(chart_data)