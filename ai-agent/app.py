import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="Code Quality Checker", layout="wide")

st.title("Code Quality Checker")
st.write("Analiza codigo contra una lista de verificacion y entrega observaciones.")

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL", "llama3-70b-8192")

code_input = st.text_area("Codigo a evaluar", height=260)
checklist_input = st.text_area(
    "Lista de verificacion (un item por linea)",
    height=200,
    placeholder="Ej: Manejo de errores\nValidacion de entradas\nSeguridad de secretos",
)

if st.button("Evaluar"):
    if not api_key:
        st.error("Falta GROQ_API_KEY en el archivo .env.")
    else:
        items = [line.strip() for line in checklist_input.splitlines() if line.strip()]
        if not items:
            st.error("Ingrese al menos un item en la lista de verificacion.")
        elif not code_input.strip():
            st.error("Ingrese el codigo a evaluar.")
        else:
            client = Groq(api_key=api_key)
            prompt = (
                "Eres un revisor de calidad de codigo. "
                "Evalua el codigo entregado con base en la lista de verificacion. "
                "Responde en una tabla de texto con columnas: Item | Estado | Observaciones | Sugerencias. "
                "Estado solo puede ser OK o ISSUE. "
                "Lista de verificacion:\n"
                f"{chr(10).join(items)}\n\n"
                "Codigo:\n"
                f"{code_input}"
            )
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "Responde en formato de tabla con separador |."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.2,
            )
            raw = response.choices[0].message.content
            st.subheader("Resultado")
            st.write(raw)
