import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("xgboost_model_linear_regression.pkl")

st.title("Prediksi Harga Berlian 💎")

# Input
carat = st.number_input("Carat", min_value=0.0, step=0.1)

cut = st.selectbox("Cut", ["Fair","Good","Very Good","Premium","Ideal"])
color = st.selectbox("Color", ["J","I","H","G","F","E","D"])
clarity = st.selectbox("Clarity", ["I1","SI2","SI1","VS2","VS1","VVS2","VVS1","IF"])

depth = st.number_input("Depth", step=0.1)
table = st.number_input("Table", step=0.1)

# Mapping HARUS sama dengan training
cut_mapping = {
    'Fair': 1, 'Good': 2, 'Very Good': 3, 'Premium': 4, 'Ideal': 5
}

color_mapping = {
    'J': 1, 'I': 2, 'H': 3, 'G': 4, 'F': 5, 'E': 6, 'D': 7
}

clarity_mapping = {
    'I1': 1, 'SI2': 2, 'SI1': 3, 'VS2': 4,
    'VS1': 5, 'VVS2': 6, 'VVS1': 7, 'IF': 8
}

if st.button("Prediksi Harga"):
    
    input_data = pd.DataFrame([[
        carat,
        cut_mapping[cut],
        color_mapping[color],
        clarity_mapping[clarity],
        depth,
        table
    ]], columns=['carat','cut','color','clarity','depth','table'])
    
    prediction = model.predict(input_data)
    
    st.success(f"Estimasi Harga: ${prediction[0]:,.2f}")