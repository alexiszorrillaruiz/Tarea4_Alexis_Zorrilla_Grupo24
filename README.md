# Calidad del Aire en Colombia: Dashboard Interactivo

## Información académica

- Universidad: Universidad Nacional Abierta y a Distancia (UNAD)
- Escuela: ECBTI
- Curso: Programación para el análisis de datos
- Código: 203008069
- Actividad: Tarea 4 - Comunicación de resultados mediante dashboard interactivo
- Estudiante: Alexis Zorrilla Ruiz
- Grupo: 24
- Tutor: Felipe Alexander Pipicano Guzmán
- Año: 2026

## 1. Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado
con Python y Streamlit para comunicar los resultados del
Análisis Exploratorio de Datos (EDA) realizado en la Tarea 3.

El análisis utiliza información sobre la calidad del aire
en Colombia y permite explorar el comportamiento de las
variables ambientales, las excedencias registradas y
las diferencias entre periodos y estaciones de monitoreo.

## 2. Fuente de datos

Dataset: Calidad del Aire en Colombia (Promedio Anual).

Fuente: IDEAM / Portal de Datos Abiertos de Colombia.

Enlace:
https://www.datos.gov.co/d/kekd-7v7h

El archivo original contiene 30.665 registros y 28 columnas.

## 3. Objetivo

Comunicar los principales resultados del análisis exploratorio
de la calidad del aire en Colombia mediante visualizaciones
interactivas y explicaciones comprensibles para usuarios
sin conocimientos especializados en estadística.

## 4. Funcionalidades del dashboard

El dashboard permite:

- Filtrar información por año.
- Seleccionar departamentos y municipios.
- Explorar diferentes variables ambientales.
- Comparar tipos de estaciones de monitoreo.
- Consultar indicadores generales.
- Visualizar tendencias temporales.
- Analizar distribuciones y correlaciones.
- Consultar los resultados de una prueba estadística.

## 5. Análisis estadístico

Se implementa una prueba t de Welch para comparar
los días de excedencias correspondientes a PM10 y PM2.5.

La prueba permite evaluar si existen diferencias
estadísticamente significativas entre los promedios
de ambos grupos.

Los resultados se recalculan según los filtros
seleccionados por el usuario.

Las asociaciones estadísticas identificadas
no implican relaciones de causalidad.

## 6. Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- SciPy
- Google Colab
- GitHub
- Streamlit Community Cloud

## 7. Estructura del repositorio

- app.py: Código principal del dashboard.
- datos.csv: Dataset utilizado.
- requirements.txt: Dependencias necesarias.
- README.md: Documentación del proyecto.

## 8. Ejecución del proyecto

Para ejecutar el dashboard en un entorno local
con Python instalado:

1. Descargar o clonar el repositorio.
2. Instalar las dependencias:

   pip install -r requirements.txt

3. Ejecutar la aplicación:

   streamlit run app.py

## 9. Dashboard publicado

https://tarea4alexiszorrillagrupo24-4h2xhkqrtxji9rar26vdip.streamlit.app

## 10. Repositorio GitHub

https://github.com/alexiszorrillaruiz/Tarea4_Alexis_Zorrilla_Grupo24

## 11. Conclusiones

El dashboard facilita la exploración y comunicación
de los resultados obtenidos durante la Tarea 3.

Las visualizaciones permiten identificar tendencias
temporales, diferencias entre variables ambientales
y relaciones estadísticas presentes en los registros.

Los resultados deben interpretarse considerando
las limitaciones de cobertura, los datos faltantes
y las diferencias entre contaminantes.

El proyecto demuestra cómo transformar un análisis
exploratorio en una herramienta interactiva
para comunicar información ambiental.
