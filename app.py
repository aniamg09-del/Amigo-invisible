import streamlit as st
import random

# Función para comprobar los nombres
def comprobar_nombres(nombres):
    for nombre in nombres:
        if nombre == "":
            return False

    if len(nombres) != len(set(nombres)):
        return False

    return True


# Función para realizar el sorteo
def realizar_sorteo(nombres):
    random.shuffle(nombres)
    asign = []

    for i in range(len(nombres)):
        amigo = nombres[(i + 1) % len(nombres)]
        asign.append([nombres[i], amigo])

    return asign


st.title("⛄ Amigo invisible 🦌")
st.write("🌟🎄 Para que mis tíos no me esclavicen 🎄🌟")
st.divider()


# Barra para seleccionar el número de participantes
numero = st.slider("¿Cuántos sois (o somos) este año?", 3, 12, 8)

# Lista de participantes
nombres = []

# Introducción de los nombres
for i in range(numero):
    nombre = st.text_input(f"Participante {i + 1}")
    nombres.append(nombre.strip().title())

# Confirmación de los nombres
confirmar = st.checkbox("Confirmar (Fijate si los nombres son correctos)")

# Botón para realizar el sorteo
if st.button("Realizar sorteo"):

    st.session_state["resultado"] = []

    if not comprobar_nombres(nombres):
        st.error("No puede haber nombres vacíos ni repetidos.")

    elif not confirmar:
        st.warning("Confirma los nombres.")

    else:
        st.session_state["resultado"] = realizar_sorteo(nombres)
        st.success("¡Listo!")

# Mostrar los resultados en cajas desplegables
if "resultado" in st.session_state:
    if st.session_state["resultado"]:

        st.subheader("Que emoción, quien te habrá tocado 🎄")
        st.write("Pulsa sobre tu nombre para saber quién te ha tocado.")

        for persona, amigo in st.session_state["resultado"]:
            with st.expander(f"🎅 {persona}"):
                st.write(f"Te ha tocado: **{amigo}** 🎁")