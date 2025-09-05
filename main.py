
import streamlit as st
import requests
import os


st.set_page_config(page_title="Weather App", layout="wide")

st.title("🌥️ LIVE WEATHER APP")



api_key='e33117559e68827b7359d2fca36eb725'

base_url = 'https://api.openweathermap.org/data/2.5/weather'

st.sidebar.header('⚙️ Settings')

#unit = st.sidebar.selectbox("Temprature Unit: ", ["Celcius", "Fahrenheit"])

#days = st.sidebar.slider('Forecast days', min_value=1, max_value=7, value=3)

show_humidity = st.sidebar.checkbox("Show Humidity", value=True)

show_wind = st.sidebar.checkbox("Show Wind Speed", value=True)

city = st.text_input('Enter City Name: ')

if st.button("Get Weather") and city:
    url = f'{base_url}?q={city}&appid={api_key}'

    r = requests.get(url)

    if r.status_code == 200:
        data = r.json()

        loc = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        #cond = data['current']['condition']['text']
        icon = data['weather'][0]['icon']
        humidity = data['main']['humidity']
        wind = data['wind']['speed']
        weather_desc = data['weather'][0]['description']


        st.subheader(f'{loc}, {country}')
        

        col1, = st.columns(1)

        with col1:
            st.write(f'🌡️ Temprature: {temp}')
            st.write(f"🌥️ Weather: {weather_desc.title()}")

        if show_humidity:
            st.write(f'  Humdity: {humidity}')

        if show_wind:
            st.write(f'Wind Speed: {wind} kph')


