import streamlit as st 
import requests
result = requests.get("https://api.open-meteo.com/v1/forecast?latitude=41.4526&longitude=12.6216&hourly=temperature_2m&current=temperature_2m,wind_speed_10m,is_day")
weather = result.json()
st.title ("weatherapp")
st. subheader ("current weather information in Anzio")
temp_c=weather["current"]["temperature_2m"]
wind_c=weather["current"]["wind_speed_10m"]

if weather["current"]["is_day"] ==1:
    day_night ="day"
else:
    day_night = "night"
col1,col2,col3=st.columns(3)
col1.metric("Temperature", temp_c,"")
col2.metric("Wind speed (km(h)", wind_c,"")
col3.metric("Day/Night", day_night,"")
st.video ("https://youtu.be/rD6FRDd9Hew?si=_E7fmk2HeWm4mFIn%22")
