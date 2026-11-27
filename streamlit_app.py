import streamlit as st
import requests

st.set_page_config(
    page_title="Genetic Disorder Risk Assessment",
    page_icon="🧬",
    layout="centered"
)

st.title("🧬 Genetic Disorder Risk Assessment System")

st.info("Educational project only. This system is not a medical diagnosis tool.")

st.header("Patient Information")

genes_mother = st.selectbox("Genes in mother's side", ["Yes", "No"])
inherited_father = st.selectbox("Inherited from father", ["Yes", "No"])
maternal_gene = st.selectbox("Maternal gene", ["Yes", "No"])
paternal_gene = st.selectbox("Paternal gene", ["Yes", "No"])
follow_up = st.selectbox("Follow-up", ["High", "Low"])

previous_pregnancy = st.selectbox(
    "History of anomalies in previous pregnancies",
    ["Yes", "No"]
)

blood_test = st.selectbox(
    "Blood test result",
    ["abnormal", "normal", "slightly abnormal"]
)

st.subheader("Symptoms")

symptom_1 = st.number_input("Symptom 1", min_value=0, max_value=1, value=0)
symptom_2 = st.number_input("Symptom 2", min_value=0, max_value=1, value=0)
symptom_3 = st.number_input("Symptom 3", min_value=0, max_value=1, value=0)
symptom_4 = st.number_input("Symptom 4", min_value=0, max_value=1, value=0)
symptom_5 = st.number_input("Symptom 5", min_value=0, max_value=1, value=0)


if st.button("Predict Genetic Disorder Risk"):
    data = {
        "genes_mother": genes_mother,
        "inherited_father": inherited_father,
        "maternal_gene": maternal_gene,
        "paternal_gene": paternal_gene,
        "follow_up": follow_up,
        "previous_pregnancy": previous_pregnancy,
        "blood_test": blood_test,
        "symptom_1": symptom_1,
        "symptom_2": symptom_2,
        "symptom_3": symptom_3,
        "symptom_4": symptom_4,
        "symptom_5": symptom_5
    }

    try:
        response = requests.post(
            "https://genetic-disorder-risk-assessment-system.onrender.com/predict",
            json=data
        )

        if response.status_code == 200:
            result = response.json()
            st.success("Prediction: " + result["prediction"])
        else:
            st.error("Flask Error: " + response.text)

    except requests.exceptions.ConnectionError:
        st.error("Flask server is not running.")
