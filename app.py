import streamlit as st
import secrets

st.set_page_config(page_title="Password Generator", page_icon="🔐")

st.title("🔐 Password Generator")
st.write("Creá tu propia contraseña segura.")

longitud = st.slider("Cantidad de caracteres", 8, 64, 16)

mayusculas = st.checkbox("Incluir mayúsculas", value=True)
numeros = st.checkbox("Incluir números", value=True)
simbolos = st.checkbox("Incluir símbolos", value=True)

letras = "abcdefghijklmnopqrstuvwxyz"

if mayusculas:
    letras = letras + "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

if numeros:
    letras = letras + "0123456789"

if simbolos:
    letras = letras + "!@#$%&*?"

if st.button("Generar contraseña"):
    contrasena = ""

    for i in range(longitud):
        contrasena = contrasena + secrets.choice(letras)

    st.success("¡Contraseña generada!")
    st.code(contrasena)