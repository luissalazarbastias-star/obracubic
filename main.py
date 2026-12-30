"""ObraCubic se cambió a https://obracubic.cl.

Esta app quedó solo como aviso para quienes guardaron el enlace antiguo.
El código original sigue en el historial de este repositorio (commit ffe228b y anteriores).
"""
import streamlit as st

st.set_page_config(page_title="ObraCubic se cambió a obracubic.cl", page_icon="🏠", layout="centered")

st.title("ObraCubic se cambió de casa")
st.write(
    "Ahora estamos en **obracubic.cl**, con dibujos en 3D, más partidas y una versión "
    "cómoda para el teléfono."
)
st.link_button("Ir a obracubic.cl", "https://obracubic.cl/", type="primary")
st.write(
    "Si ya tenías cuenta, entra con el mismo correo y contraseña. "
    "Si no la recuerdas, toca **¿Olvidaste tu contraseña?** en la página nueva."
)
st.caption("¿Necesitas ayuda? Escríbenos a contacto.obracubic@gmail.com o al WhatsApp +56 9 3297 3037.")
