import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(layout="wide")

st.title("Folium Map Test")

m = folium.Map(
    location=[14.5995, 120.9842],
    zoom_start=14,
    tiles="OpenStreetMap"
)

folium.Marker(
    [14.5995, 120.9842],
    popup="Manila"
).add_to(m)

st_folium(
    m,
    width=900,
    height=600,
    returned_objects=[]
)
