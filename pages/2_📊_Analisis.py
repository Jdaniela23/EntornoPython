import streamlit as st
import pandas as pd

st.title("🐱 Encuesta de Gatos")

st.write("En esta sección puedes responder nuestra encuesta sobre gatos y ver los resultados.")

# --- Encuesta ---
st.subheader("📝 Cuestionario")

# Preguntas
nombre = st.text_input("Nombre (opcional)")
edad = st.slider("Edad de tu gato:", 8, 80, 25)

gato_favorito = st.selectbox(
    "¿Cuál es tu raza de gato favorita?",
    ["Siames", "Persa", "Bengala", "Maine Coon", "Otro"]
)

cantidad_gatos = st.number_input("¿Cuántos gatos tienes?", min_value=0, max_value=8, value=1)

actividad_favorita = st.multiselect(
    "¿Qué actividades disfrutas hacer con tu gato?",
    ["Jugar", "Acurrucarse", "Dar comida", "Cepillarlo", "Tomar fotos"]
)

amor_gatos = st.radio(
    "¿Qué tanto amas a los gatos?",
    ["Mucho 🥰", "Moderadamente 😺", "Poco 😐"]
)

# Botón para guardar respuestas
if st.button("Enviar encuesta"):
    respuesta = {
        "Nombre": nombre,
        "Edad": edad,
        "Raza Favorita": gato_favorito,
        "Cantidad de Gatos": cantidad_gatos,
        "Actividades Favoritas": ", ".join(actividad_favorita),
        "Amor por Gatos": amor_gatos
    }
    
    # Guardar temporalmente en sesión
    if "respuestas" not in st.session_state:
        st.session_state.respuestas = []
    st.session_state.respuestas.append(respuesta)
    
    st.success("✅ ¡Gracias por participar!")

# Mostrar resultados acumulados
if "respuestas" in st.session_state and st.session_state.respuestas:
    st.subheader("📊 Resultados de la Encuesta")
    df_respuestas = pd.DataFrame(st.session_state.respuestas)
    st.dataframe(df_respuestas)
    
    # Gráfico: Cantidad de gatos
    st.subheader("🐾 Cantidad de gatos por participante")
    st.bar_chart(df_respuestas["Cantidad de Gatos"])
    
    # Gráfico: Amor por gatos
    st.subheader("💖 Nivel de amor por los gatos")
    st.bar_chart(df_respuestas["Amor por Gatos"].value_counts())
