import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("placement_model.pkl","rb"))
scaler = pickle.load(open("scaler.pkl","rb"))

st.title("🎓 Student Placement Predictor")

cgpa = st.slider("Select CGPA", 0.0, 10.0, 6.0)
iq = st.slider("Select IQ", 50, 150, 100)

if st.button("Predict Placement"):

    student = pd.DataFrame([[cgpa, iq]], columns=['cgpa','iq'])
    student_scaled = scaler.transform(student)

    prob = model.predict_proba(student_scaled)[0][1]

    st.write(f"Placement Probability: {prob*100:.2f}%")

    if prob > 0.5:
        st.success("Likely to be PLACED ✅")
    else:
        st.error("Likely NOT placed ❌")