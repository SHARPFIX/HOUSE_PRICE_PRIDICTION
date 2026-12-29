

import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")
features = joblib.load("model_features.pkl")

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
.main-title {
    text-align: center;
    color: #17365D;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #555;
    font-size: 17px;
}
.stButton > button {
    width: 100%;
    background-color: #17365D;
    color: white;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🏠 House Price Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Machine Learning Based House Price Estimation</div>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("Enter House Details")

# Input fields
col1, col2 = st.columns(2)

with col1:
    overall_qual = st.slider(
        "Overall Quality",
        1, 10, 7
    )

    gr_liv_area = st.number_input(
        "Living Area (sq ft)",
        min_value=100,
        max_value=10000,
        value=1710
    )

    garage_cars = st.number_input(
        "Garage Capacity",
        min_value=0,
        max_value=5,
        value=2
    )

with col2:
    total_bsmt_sf = st.number_input(
        "Basement Area (sq ft)",
        min_value=0,
        max_value=5000,
        value=856
    )

    year_built = st.number_input(
        "Year Built",
        min_value=1800,
        max_value=2026,
        value=2003
    )

st.divider()

# Prediction
if st.button("Predict House Price"):

    input_data = pd.DataFrame(
        [[overall_qual, gr_liv_area, garage_cars,
          total_bsmt_sf, year_built]],
        columns=features
    )

    prediction = model.predict(input_data)[0]

    st.success("Prediction Completed Successfully!")

    st.metric(
        label="Estimated House Price",
        value=f"${prediction:,.0f}"
    )

    st.caption(
        "This is an estimated price based on the trained model, "
        "not a guaranteed market value."
    )

st.divider()

st.caption("Developed using Python, Pandas, Scikit-learn and Streamlit.")
