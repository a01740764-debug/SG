import streamlit as st

st.title("Mi primer App de Streamlit")
st.header("Esto es un encabezado de prueba")
st.markdown("Esto es texto **markdown en negritas**")

msg = st.text_input("Enter a custom message:", "Hello, Streamlit!")
st.write(f"Mensaje personalizado: {msg}")

low, high = st.slider("Select a range of values", 0.0, 100.0, (25.0, 75.0))
st.write(f"Selected range: {low} to {high}")

streamlit run app.pyimport streamlit as st

st.title("Mi primer App de Streamlit")
st.header("Esto es un encabezado de prueba")
st.markdown("Esto es texto **markdown en negritas**")

msg = st.text_input("Enter a custom message:", "Hello, Streamlit!")
st.write(f"Mensaje personalizado: {msg}")

low, high = st.slider("Select a range of values", 0.0, 100.0, (25.0, 75.0))
st.write(f"Selected range: {low} to {high}")

