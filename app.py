import streamlit as st
import secrets

st.set_page_config(page_title="Password Generator", page_icon="🔐")

st.title("🔐 Password Generator")
st.write("Creá tu propia contraseña segura.")

longitud = st.number_input("Cantidad de caracteres", value=16, step=1)

if longitud < 8:
    st.error("El mínimo es de 8 caracteres.")

elif longitud > 64:
    st.error("El máximo es de 64 caracteres.")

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

if st.button("Generar contraseña", disabled=not (8 <= longitud <= 64)):
    st.session_state["contrasena"] = ""

    for i in range(longitud):
        st.session_state["contrasena"] += secrets.choice(letras)

if "contrasena" in st.session_state:
    st.success("¡Contraseña generada!")
    st.code(st.session_state["contrasena"])