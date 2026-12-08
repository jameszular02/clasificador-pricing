# app.py – Interfaz para probar el clasificador (Enfoque A)
# Proyecto Final CIA002 · Clasificar solicitudes del buzón de Pricing
# Cómo correrla:  py -m streamlit run app.py   (modelo.joblib debe estar en esta misma carpeta)

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Clasificador de solicitudes de Pricing")
st.title("Clasificador de solicitudes de Pricing")
st.caption("Proyecto Final CIA002 · Enfoque A (TF-IDF + Naive Bayes). "
           "Es una sugerencia: una persona confirma la categoría.")


@st.cache_resource            # carga el modelo una sola vez
def cargar_modelo():
    return joblib.load("modelo.joblib")


modelo = cargar_modelo()

texto = st.text_area("Pega aquí el correo (asunto y cuerpo):", height=180)

if st.button("Clasificar"):
    if not texto.strip():
        st.warning("Escribe o pega un correo primero.")
    else:
        categoria = modelo.predict([texto])[0]                 # categoría con más probabilidad
        probabilidades = modelo.predict_proba([texto])[0]      # probabilidad de cada categoría
        st.success(f"Categoría sugerida: {categoria}")
        tabla = pd.DataFrame({"Probabilidad": probabilidades}, index=modelo.classes_)
        st.bar_chart(tabla)
