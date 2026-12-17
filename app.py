import streamlit as st
import joblib

model = joblib.load("AI_Resume_Screening_Model.pkl")

st.title("AI Based Resume Screening System")
st.write("Enter Resume Skills")

skills = st.text_area("Resume Skills")

if st.button("Predict"):
    if skills.strip():
        result = model.predict([skills])
        st.success("Predicted Category: " + result[0])
    else:
        st.warning("Please enter resume skills")
