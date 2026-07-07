import streamlit as st

from models.category import Category
from services.tournament_service import TournamentService

st.set_page_config(
    page_title="MSP Tournament Scheduler",
    page_icon="🎾",
    layout="wide"
)

if "service" not in st.session_state:
    st.session_state.service = TournamentService()

service = st.session_state.service

st.title("🎾 MSP Tournament Scheduler")
st.subheader("Generador de Categorías")

nombre = st.text_input(
    "Nombre de la Categoría",
    value="12B"
)

cantidad_grupos = st.number_input(
    "Cantidad de grupos",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

grupos_texto = []

for i in range(cantidad_grupos):

    grupos_texto.append(
        st.text_input(
            f"Grupo {i+1}",
            key=f"grupo_{i}",
            placeholder="Ejemplo: 1,2,3,4"
        )
    )

if st.button("Agregar Categoría"):

    grupos = []

    for texto in grupos_texto:

        if texto.strip() == "":
            continue

        grupo = [int(x.strip()) for x in texto.split(",")]

        grupos.append(grupo)

    categoria = Category(
        nombre,
        grupos
    )

    service.add_category(categoria)

    st.success("Categoría agregada correctamente.")

st.divider()

c1, c2, c3 = st.columns(3)

c1.metric(
    "Categorías",
    service.total_categories()
)

c2.metric(
    "Grupos",
    service.total_groups()
)

c3.metric(
    "Partidos",
    service.total_matches()
)

st.divider()

st.header("Categorías")

for categoria in service.get_categories():

    with st.expander(f"🏆 {categoria.name}", expanded=False):

        st.write("### Grupos")

        for i, grupo in enumerate(categoria.groups, start=1):
            st.write(f"Grupo {i}: {grupo}")

        st.write("### Partidos")

        for partido in categoria.matches:

            st.write(
                f"{partido['categoria']} | "
                f"G{partido['grupo']} | "
                f"{partido['pareja1']} vs {partido['pareja2']}"
            )