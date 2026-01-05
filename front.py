import streamlit as st
import requests

st.title("Product Feature Extractor")

url = "http://backend:8000/get_features/"

product = st.text_input("Enter the product name:")

if st.button("Get Features"):
    response = requests.post(url, json={"product": product})
    if response.status_code == 200:
        output = response.json()
        st.write("Top 3 Key Features:")
        st.write(output["features"])
        

