"""Dashboard de calidad del aire en Colombia - UNAD, Grupo 24."""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from scipy.stats import ttest_ind

st.set_page_config(page_title="Calidad del aire en Colombia", page_icon="🌿", layout="wide")
st.title("Calidad del aire en Colombia")
st.caption("Análisis interactivo basado en la Tarea 3 | Alexis Zorrilla Ruiz | Grupo 24")

@st.cache_data
def cargar_datos():
    ruta = Path(__file__).with_name("datos.csv")
    df = pd.read_csv(ruta, low_memory=False)
    # Conservar registros sin información del tipo de estación
    df["Tipo de Estación"] = df["Tipo de Estación"].fillna("Sin información")
    df["Año_num"] = pd.to_numeric(df["Año"].astype(str).str.replace(",", "", regex=False), errors="coerce")
    for col in ["Días de excedencias", "Excedencias limite actual", "Representatividad Temporal"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df

try:
    datos = cargar_datos()
except (FileNotFoundError, pd.errors.ParserError) as exc:
    st.error(f"No se pudo cargar datos.csv junto a app.py: {exc}")
    st.stop()

st.sidebar.header("Filtros")
def filtro(col, titulo):
    opciones = sorted(datos[col].dropna().astype(str).unique().tolist())
    return st.sidebar.multiselect(titulo, opciones, default=opciones)

anios = sorted(datos["Año_num"].dropna().astype(int).unique().tolist())
sel_anios = st.sidebar.multiselect("Años", anios, default=anios)
sel_deptos = filtro("Nombre del Departamento", "Departamentos")
sel_municipios = filtro("Nombre del Municipio", "Municipios")
sel_variables = filtro("Variable", "Variables ambientales / contaminantes")
sel_tipos = filtro("Tipo de Estación", "Tipos de estación")

filtrado = datos[
    datos["Año_num"].isin(sel_anios)
    & datos["Nombre del Departamento"].isin(sel_deptos)
    & datos["Nombre del Municipio"].isin(sel_municipios)
    & datos["Variable"].isin(sel_variables)
    & datos["Tipo de Estación"].isin(sel_tipos)
].copy()
if filtrado.empty:
    st.warning("No hay registros con los filtros actuales. Amplía la selección.")
    st.stop()

st.subheader("Resumen general")
a, b, c, d = st.columns(4)
a.metric("Registros", f"{len(filtrado):,}")
b.metric("Departamentos", filtrado["Nombre del Departamento"].nunique())
c.metric("Municipios", filtrado["Nombre del Municipio"].nunique())
d.metric("Promedio de días de excedencias", f"{filtrado['Días de excedencias'].mean():.2f}")
st.info("Los indicadores y gráficos corresponden a los filtros activos. Los promedios se calculan por registro, no por municipio.")

st.subheader("Evolución temporal")
tendencia = filtrado.groupby("Año_num", as_index=False)["Días de excedencias"].mean().sort_values("Año_num")
fig = px.line(tendencia, x="Año_num", y="Días de excedencias", markers=True,
              labels={"Año_num": "Año", "Días de excedencias": "Promedio de días de excedencias"})
st.plotly_chart(fig, use_container_width=True)
st.caption("Los cambios anuales pueden reflejar diferencias en la cobertura y composición de los registros; no implican causalidad.")

st.subheader("Comparaciones de variables y estaciones")
por_variable = filtrado.groupby("Variable", as_index=False)["Días de excedencias"].mean()
st.plotly_chart(px.bar(por_variable, x="Variable", y="Días de excedencias",
                       labels={"Días de excedencias": "Promedio de días de excedencias"}), use_container_width=True)
por_estacion = filtrado.dropna(subset=["Tipo de Estación"]).groupby(
    ["Variable", "Tipo de Estación"], as_index=False)["Días de excedencias"].mean()
st.plotly_chart(px.bar(por_estacion, x="Variable", y="Días de excedencias", color="Tipo de Estación",
                       barmode="group", labels={"Días de excedencias": "Promedio de días de excedencias"}),
                use_container_width=True)
st.caption("Las variables pueden tener distintas unidades y criterios de excedencia. Evita interpretar sus promedios como concentraciones comparables.")

st.subheader("Distribución de días de excedencias")
st.plotly_chart(px.histogram(filtrado, x="Días de excedencias", nbins=45,
                             labels={"Días de excedencias": "Días de excedencias"}), use_container_width=True)

st.subheader("Correlaciones")
columnas = ["Días de excedencias", "Excedencias limite actual", "Representatividad Temporal"]
matriz = filtrado[columnas].corr()
st.plotly_chart(px.imshow(matriz, text_auto=".2f", zmin=-1, zmax=1,
                          color_continuous_scale="RdBu_r", aspect="auto"), use_container_width=True)
st.caption("La correlación describe asociación, no demuestra una relación de causa y efecto.")

st.subheader("Prueba estadística: PM10 frente a PM2.5")
st.write("Se aplica la prueba t de Welch a los días de excedencias de ambos grupos dentro de los filtros actuales.")
pm10 = filtrado.loc[filtrado["Variable"] == "PM10", "Días de excedencias"].dropna()
pm25 = filtrado.loc[filtrado["Variable"] == "PM2.5", "Días de excedencias"].dropna()
if len(pm10) >= 2 and len(pm25) >= 2 and pm10.var() > 0 and pm25.var() > 0:
    t, p = ttest_ind(pm10, pm25, equal_var=False)
    x, y, z = st.columns(3)
    x.metric("Estadístico t", f"{t:.4f}")
    y.metric("Valor p", f"{p:.3e}")
    z.metric("Significancia (α)", "0.05")
    st.write("Existe una diferencia estadísticamente significativa entre las medias." if p < 0.05
             else "No se encontró evidencia suficiente de una diferencia entre las medias.")
    st.caption(f"Registros PM10: {len(pm10)} | Registros PM2.5: {len(pm25)}. La prueba compara registros y no controla por estación, año ni dependencia temporal.")
else:
    st.info("Se requieren al menos dos observaciones y variabilidad en ambos grupos PM10 y PM2.5 para calcular la prueba.")

st.subheader("Conclusiones y limitaciones")
st.markdown("""
- En la Tarea 3 se observó una asociación positiva fuerte (aproximadamente 0,85) entre excedencias del límite actual y días de excedencias.
- También se identificaron valores atípicos y diferencias temporales en las mediciones.
- Estas observaciones corresponden al análisis original; los resultados visuales de arriba cambian con los filtros.
- Los datos faltantes, la cobertura desigual y las diferencias entre contaminantes limitan las comparaciones directas.
""")
