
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
    amigos = nombres.copy()

    # Realizar emparejamientos aleatorios
    while True:
        random.shuffle(amigos)

        if all(persona != amigo for persona, amigo in zip(nombres, amigos)):
            break

    asign = dict(zip(nombres, amigos))

    # Mezclar el orden en el que aparecen los participantes
    orden = nombres.copy()

    while True:
        random.shuffle(orden)

        if all(asign[orden[i]] != orden[i + 1]
               for i in range(len(orden) - 1)):
            break

    resultado = []

    for persona in orden:
        resultado.append([persona, asign[persona]])

    return resultado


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
        st.write("Pulsa sobre tu nombre para saber quién te ha tocado."
                "(Mira solo el tuyo eehh, que nos conocemos 🧐)")
        st.write("(Mira solo el tuyo eehh, que nos conocemos 🧐)") 

        for persona, amigo in st.session_state["resultado"]:
            with st.expander(f"🎅 {persona}"):
                st.write(f"Te ha tocado: **{amigo}** 🎁")
