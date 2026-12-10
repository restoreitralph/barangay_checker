import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Native Streamlit Map Test",
    layout="wide"
)

st.title("Native Streamlit Map Test")

df = pd.DataFrame({
    "lat": [14.5995, 14.5547, 14.6760],
    "lon": [120.9842, 121.0244, 121.0437],
    "location": [
        "Manila",
        "Makati",
        "Quezon City"
    ]
})

st.write("Testing native Streamlit map rendering.")

st.map(
    df,
    latitude="lat",
    longitude="lon",
    zoom=10,
    height=600
)

st.success("Native map component submitted.")


# import streamlit as st
# import streamlit.components.v1 as components
# import folium

# st.set_page_config(layout="wide")

# st.title("Folium HTML Rendering Test")

# m = folium.Map(
#     location=[14.5995, 120.9842],
#     zoom_start=14,
#     tiles="OpenStreetMap"
# )

# folium.Marker(
#     location=[14.5995, 120.9842],
#     popup="Manila"
# ).add_to(m)

# components.html(
#     m.get_root().render(),
#     height=600,
#     scrolling=False
# )

# st.success("Folium HTML component was submitted for rendering.")

### anada one ###


# import streamlit as st
# import folium
# from streamlit_folium import st_folium

# st.set_page_config(layout="wide")

# st.title("Folium Map Test")

# m = folium.Map(
#     location=[14.5995, 120.9842],
#     zoom_start=14,
#     tiles="OpenStreetMap"
# )

# folium.Marker(
#     [14.5995, 120.9842],
#     popup="Manila"
# ).add_to(m)

# st_folium(
#     m,
#     width=900,
#     height=600,
#     returned_objects=[]
# )
