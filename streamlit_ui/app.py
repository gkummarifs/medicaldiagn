import streamlit as st
import requests

st.title("🩺 AI Medical Diagnostics Assistant")

symptom_input = st.text_area("Describe your symptoms")

if st.button("Get Diagnosis"):
    state_input = {
        "input": symptom_input,
        "symptom_area": "",
        "diagnosis": ""
    }

#* THIS IS THE CODE USED FOR CALLING API, THIS IS THE ONLY 3 LINES OF CODE ACTUALLY NEEDED
    try:
        response = requests.post(
            "https://medicaldiagn.onrender.com/diagnose/invoke",
            #"http://127.0.0.1:8001/diagnose/invoke",
            
            ##* OR
            
            ##* http://localhost:8001/diagnose/invoke,

            headers={"Content-Type": "application/json"},
            json={"input": state_input}  # ✅ wrap state in "input"
        )

        data = response.json()
        st.write("DEBUG Raw JSON:", data)  # Optional debug

        st.subheader("Symptom Area Detected:")
        st.write(data.get("symptom_area", "N/A"))

        st.subheader("AI Diagnosis Suggestion:")
        st.write(data.get("diagnosis", "N/A"))

    except Exception as e:
        st.error(f"Failed to get diagnosis: {e}")
