import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("fraud_model.pkl")

st.set_page_config(page_title="Fraud Detection", page_icon="💳")

st.title("💳 Credit Card Fraud Detection")
st.write("Enter transaction details to check if it's FRAUD or SAFE")

# Input fields
time = st.number_input("Transaction Time")
amount = st.number_input("Transaction Amount")

v_features = []
for i in range(1, 29):
    v = st.number_input(f"V{i}")
    v_features.append(v)

# Predict button
if st.button("Check Fraud 🚨"):
    input_data = np.array([[time] + v_features + [amount]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("🚨 FRAUD TRANSACTION DETECTED!")
    else:
        st.success("✅ SAFE TRANSACTION")
