import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Configuración de página
st.set_page_config(
    page_title="Dashboard Interactivo",
    page_icon="📊",
    layout="wide"
)

# Título
st.title("📊 Dashboard Interactivo en Streamlit")
st.markdown("Aplicación con carga de datos, filtros, gráficos y descarga de información.")
st.markdown("---")

# Sidebar
st.sidebar.header("⚙️ Panel de configuración")

opcion = st.sidebar.selectbox(
    "Selecciona una sección:",
    ["Dashboard", "Simulador", "Acerca de"]
)

# Crear datos por defecto
datos_default = pd.DataFrame({
    "Mes": ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"],
    "Ventas": np.random.randint(1000, 5000, 6),
    "Gastos": np.random.randint(500, 3000, 6),
    "Clientes": np.random.randint(50, 300, 6)
})

# Cargar archivo CSV
archivo = st.sidebar.file_uploader("Sube un archivo CSV", type=["csv"])

if archivo is not None:
    data = pd.read_csv(archivo)
    st.sidebar.success("Archivo cargado correctamente")
else:
    data = datos_default

# Sección Dashboard
if opcion == "Dashboard":
    st.header("📈 Análisis de Datos")

    st.subheader("Vista previa de los datos")
    st.dataframe(data, use_container_width=True)

    columnas_numericas = data.select_dtypes(include=np.number).columns.tolist()

    if len(columnas_numericas) > 0:
        columna = st.selectbox(
            "Selecciona una columna numérica para analizar:",
            columnas_numericas
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Promedio", round(data[columna].mean(), 2))

        with col2:
            st.metric("Valor máximo", data[columna].max())

        with col3:
            st.metric("Valor mínimo", data[columna].min())

        st.markdown("---")

        st.subheader("📊 Gráfico de barras")

        fig = px.bar(
            data,
            x=data.index,
            y=columna,
            title=f"Análisis de {columna}",
            labels={"index": "Registro", columna: columna}
        )

        st.plotly_chart(fig, use_container_width=True)

        # Descargar datos
        csv = data.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Descargar datos en CSV",
            data=csv,
            file_name="datos_analizados.csv",
            mime="text/csv"
        )

    else:
        st.warning("El archivo no tiene columnas numéricas para analizar.")

# Sección Simulador
elif opcion == "Simulador":
    st.header("🧮 Simulador de Ganancias")

    precio = st.number_input("Precio por producto", min_value=0.0, value=25.0)
    cantidad = st.number_input("Cantidad vendida", min_value=0, value=100)
    costo = st.number_input("Costo total", min_value=0.0, value=1200.0)

    ingresos = precio * cantidad
    ganancia = ingresos - costo
    margen = (ganancia / ingresos) * 100 if ingresos > 0 else 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Ingresos", f"S/ {ingresos:.2f}")

    with col2:
        st.metric("Ganancia", f"S/ {ganancia:.2f}")

    with col3:
        st.metric("Margen", f"{margen:.2f}%")

    if ganancia > 0:
        st.success("El negocio genera ganancias.")
    elif ganancia == 0:
        st.info("El negocio está en punto de equilibrio.")
    else:
        st.error("El negocio genera pérdidas.")

# Sección Acerca de
else:
    st.header("ℹ️ Acerca de la aplicación")

    st.write("""
    Esta aplicación fue creada con Streamlit y permite:

    - Cargar archivos CSV.
    - Visualizar datos en una tabla.
    - Analizar columnas numéricas.
    - Crear gráficos interactivos.
    - Simular ingresos, costos y ganancias.
    - Descargar los datos procesados.
    """)

# Footer
st.markdown("---")
st.markdown("**Aplicación desarrollada con Streamlit, Pandas, NumPy y Plotly** 🚀")
