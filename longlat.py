import streamlit as st
import pandas as pd

st.set_page_config(page_title="Latitude & Longitude Mapper")

st.title("Latitude & Longitude Map App")

st.write("Enter coordinates to display a location on the map.")

latitude = st.number_input(
    "Enter Latitude",
    value=0.0,
    format="%.6f"
)

longitude = st.number_input(
    "Enter Longitude",
    value=0.0,
    format="%.6f"
)


location = pd.DataFrame({
    "lat": [latitude],
    "lon": [longitude]
})


st.map(location)


st.success(f"Selected Location: Latitude {latitude}, Longitude {longitude}")

st.markdown("""
---
**Developed by:**  
Kemal Lemnuro Awol, MD, MPH Candidate  
Johns Hopkins Bloomberg School of Public Health
""")