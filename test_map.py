# ============================================================
# PYDECK MAP RENDERING TEST
# ============================================================

import streamlit as st
import pandas as pd
import pydeck as pdk

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="PyDeck Map Test",
    page_icon="🗺️",
    layout="wide"
)

st.title("🗺️ PyDeck Map Rendering Test")

st.markdown(
    """
    Testing whether PyDeck can render an interactive map
    independently of Folium.
    """
)

# ============================================================
# SAMPLE LOCATIONS
# ============================================================

locations = pd.DataFrame({
    "Location": [
        "Manila",
        "Makati",
        "Quezon City"
    ],
    "Latitude": [
        14.5995,
        14.5547,
        14.6760
    ],
    "Longitude": [
        120.9842,
        121.0244,
        121.0437
    ]
})

# ============================================================
# MAP LAYER
# ============================================================

scatter_layer = pdk.Layer(
    "ScatterplotLayer",
    data=locations,
    get_position="[Longitude, Latitude]",
    get_color=[255, 0, 0, 220],
    get_radius=500,
    radius_min_pixels=8,
    pickable=True
)

# ============================================================
# MAP VIEW
# ============================================================

view_state = pdk.ViewState(
    latitude=14.5995,
    longitude=120.9842,
    zoom=10,
    pitch=0,
    bearing=0
)

# ============================================================
# CREATE MAP
# ============================================================

deck = pdk.Deck(
    layers=[scatter_layer],
    initial_view_state=view_state,
    map_style=pdk.map_styles.CARTO_DARK,
    tooltip={
        "html": (
            "<b>{Location}</b><br/>"
            "Latitude: {Latitude}<br/>"
            "Longitude: {Longitude}"
        ),
        "style": {
            "backgroundColor": "white",
            "color": "black"
        }
    }
)

# ============================================================
# RENDER MAP
# ============================================================

st.subheader("Interactive PyDeck Map")

st.pydeck_chart(
    deck,
    use_container_width=True,
    height=600
)

# ============================================================
# SAMPLE DATA
# ============================================================

st.subheader("Sample Locations")

st.dataframe(
    locations,
    use_container_width=True,
    hide_index=True
)

st.success("PyDeck map component submitted for rendering.")
    


# import streamlit as st
# import pandas as pd

# st.set_page_config(
#     page_title="Native Streamlit Map Test",
#     layout="wide"
# )

# st.title("Native Streamlit Map Test")

# df = pd.DataFrame({
#     "lat": [14.5995, 14.5547, 14.6760],
#     "lon": [120.9842, 121.0244, 121.0437],
#     "location": [
#         "Manila",
#         "Makati",
#         "Quezon City"
#     ]
# })

# st.write("Testing native Streamlit map rendering.")

# st.map(
#     df,
#     latitude="lat",
#     longitude="lon",
#     zoom=10,
#     height=600
# )

# st.success("Native map component submitted.")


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
