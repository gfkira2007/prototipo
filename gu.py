# peru_delincuencia_streamlit.py
# App Streamlit (en español) para mostrar datos generales sobre delincuencia en el Perú.
# Fuentes: INEI (ENAPRES), Ministerio del Interior (SIDPOL / Observatorio), DATACRIM.
# Diseñado para pegar directamente en un repositorio GitHub.

import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title='Delincuencia en Perú - Resumen (ENAPRES / SIDPOL)', layout='wide')

st.title('Resumen: Delincuencia en el Perú (fuentes oficiales)')
st.markdown(
    """
    **Descripción**: Esta pequeña app muestra cifras clave extraídas de los informes oficiales (INEI - ENAPRES y SIDPOL / Observatorio del MININTER).
    Los datos incluidos aquí son ejemplos extractados de los boletines oficiales (semestre móvil Ene-Jun 2024 y reportes 2024). Siempre revisa las fuentes originales enlazadas más abajo.
    """
)

# --- Cifras clave (extraídas de INEI - ENAPRES Enero-Junio 2024) ---
st.header('Cifras clave (ENAPRES — Ene-Jun 2024)')

metrics = {
    'Victimización (población urbana 15+)'        : 27.7,   # %
    'Victimización en ciudades (>=20k hab)'       : 29.7,   # %
    'Víctimas de delitos con arma de fuego'       : 9.5,    # %
    'Robo dinero/cartera/celular (incidencia)'   : 12.0,   # % (tasa sobre población 15+ urbana)
    'Porcentaje de víctimas que denunciaron'     : 16.7    # % (ENAPRES, tasa de denuncia aproximada)
}

col1, col2, col3 = st.columns(3)
col1.metric('Victimización (urbana 15+)', f"{metrics['Victimización (población urbana 15+)']}%")
col2.metric('Víctimas con arma de fuego', f"{metrics['Víctimas de delitos con arma de fuego']}%")
col3.metric('Denuncia entre víctimas', f"{metrics['Porcentaje de víctimas que denunciaron']}%")

st.markdown('**Nota:** los porcentajes son tomados del boletín ENAPRES (INEI) — semestre móvil Enero–Junio 2024.')

# --- Gráfico simple ---
st.subheader('Comparación: principales tipos de hechos (tasa en población urbana 15+)')
chart_df = pd.DataFrame({
    'Hecho': ['Robo dinero/cartera/celular', 'Intento de robo', 'Estafa', 'Robo de vehículo'],
    'Tasa (%)': [12.0, 5.7, 4.9, 2.3]
})

chart = alt.Chart(chart_df).mark_bar().encode(
    x=alt.X('Hecho', sort=None),
    y='Tasa (%)',
    tooltip=['Hecho', 'Tasa (%)']
).properties(width=700, height=350)

st.altair_chart(chart, use_container_width=True)

# --- Recursos / evidencia / enlaces para GitHub ---
st.header('Fuentes y enlaces')
st.markdown(
    """
    - INEI — *Estadísticas de seguridad ciudadana (ENAPRES)*: boletines y PDF (Ej. Enero–Junio 2024). 
    - MININTER — Reporte de denuncias registradas en SIDPOL (2024) y base de datos pública de hechos delictivos (archivo CSV disponible en el Observatorio).
    - DATACRIM (INEI) — paneles interactivos y mapas para explorar delitos por departamento y distrito.

    > **Uso en GitHub**: Si pegas este archivo en un repositorio, agrega los PDFs/CSV que quieras mostrar en una carpeta `data/` y modifica la sección de carga (ej. `pd.read_csv('data/sidpol_2024.csv')`) para reproducir los análisis.
    """
)

st.subheader('Enlaces sugeridos para incluir en tu repositorio')
st.markdown(
    "- INEI (ENAPRES) — boletín Ene-Jun 2024\n- MININTER (SIDPOL) — reporte 2024 / base de datos de denuncias\n- DATACRIM (INEI) — panel interactivo\n\n"
)

st.caption('Generado como plantilla — revisa siempre las fuentes originales antes de publicar.')

# --- Footer con instrucción para actualizar datos ---
st.markdown('---')
st.markdown('**Cómo actualizar**: sustituye los valores en el diccionario `metrics` o carga archivos CSV reales en `chart_df` con `pd.read_csv()` para mostrar cifras actualizadas.')
