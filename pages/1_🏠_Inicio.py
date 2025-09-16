import streamlit as st

# Título principal
st.markdown('<h1 style="color:blue;">🐱 Bienvenido! <br/> Aprende sobre los Gatos</h1>', unsafe_allow_html=True)
st.subheader("Descubre, analiza y disfruta del mundo felino")

# Descripción inicial
st.markdown("""
Esta aplicación está dedicada a los amantes de los gatos.  
Aquí puedes:
- Conocer curiosidades sobre los gatos.
- Analizar datos relacionados con ellos.
- Explorar imágenes adorables de gatitos.
""")

st.info("Usa el menú lateral para navegar entre **Inicio**, **Análisis** y **Configuración**.")

# Imágenes de gatos en columnas
st.markdown("### 🐾 ")
col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://static.streamlit.io/examples/cat.jpg", caption="Gatito curioso")

with col2:
    st.image("https://images.unsplash.com/photo-1592194996308-7b43878e84a6?crop=entropy&cs=tinysrgb&fit=max&h=300&w=400", caption="Gato juguetón")

with col3:
    st.image("https://images.unsplash.com/photo-1518791841217-8f162f1e1131?crop=entropy&cs=tinysrgb&fit=max&h=300&w=400", caption="Gatito dormilón")

# Mensaje final
st.markdown("""
Disfruta explorando nuestra aplicación y no olvides consentir a tu gato hoy 🐾!
""")
