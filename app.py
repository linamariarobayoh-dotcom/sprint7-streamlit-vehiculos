import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


# === Configuración básica de la página ===
st.set_page_config(page_title="Anuncios de Vehículos", layout="wide")
st.header("Panel de Análisis de Anuncios de Vehículos")


# === Carga de datos ===
CSV_PATH = 'vehicles_us.csv' # si cambiaste el nombre/ubicación, actualiza esto


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


try:
    car_data = load_data(CSV_PATH)
    st.success("Datos cargados correctamente ✅")
except FileNotFoundError:
    st.error(f"No se encontró el archivo {CSV_PATH}. Colócalo en la carpeta del proyecto.")
    st.stop()


# === Selecciones (opcionales y amigables para empezar) ===
num_cols = car_data.select_dtypes(include='number').columns.tolist()
if len(num_cols) == 0:
    st.error("No hay columnas numéricas para graficar.")
    st.stop()


col_x = st.selectbox("Columna numérica para el histograma:", options=num_cols, index=0)
col_scatter_x = st.selectbox("Eje X (dispersión):", options=num_cols, index=min(1, len(num_cols)-1))
col_scatter_y = st.selectbox("Eje Y (dispersión):", options=num_cols, index=0)


st.markdown("---")


# === Controles (elige uno o ambos) ===
b1, b2 = st.columns(2)
with b1:
    hist_button = st.button('Construir histograma')
with b2:
    scatter_button = st.button('Construir gráfico de dispersión')


# Versión con checkboxes (opcional):
# build_hist = st.checkbox('Mostrar histograma')
# build_scatter = st.checkbox('Mostrar dispersión')


# === Lógica de gráficos ===
if hist_button: # o: if build_hist:
    st.write(f'Creación de un histograma para **{col_x}**')
    fig = go.Figure(data=[go.Histogram(x=car_data[col_x])])
    fig.update_layout(title_text=f'Distribución de {col_x}')
    st.plotly_chart(fig, use_container_width=True)


if scatter_button: # o: if build_scatter:
    st.write(f'Creación de un gráfico de dispersión: **{col_scatter_x}** vs **{col_scatter_y}**')
    fig2 = px.scatter(car_data, x=col_scatter_x, y=col_scatter_y, opacity=0.6,
    title=f'{col_scatter_x} vs {col_scatter_y}')
    st.plotly_chart(fig2, use_container_width=True)