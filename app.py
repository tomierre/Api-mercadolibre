import streamlit as st
from google.cloud import bigquery
from google.oauth2 import service_account
import pandas as pd
import plotly.express as px

# --- 1. CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(
    page_title="Monitor de Mercado Libre",
    page_icon="🎧",
    layout="wide"
)

# --- 2. CONEXIÓN A BIGQUERY ---
# Usamos @st.cache_data para que si recargas la página, no gaste querys de más
@st.cache_data
def cargar_datos_bq():
    # Tus credenciales
    key_path = "TU_ARCHIVO_DE_CREDENCIALES.json"
    
    # Configuración del proyecto
    project_id = "TU_PROYECTO_ID_AQUI"
    dataset_id = "TU_DATASET_AQUI"
    table_id = "TU_TABLA_AQUI"
    
    try:
        credentials = service_account.Credentials.from_service_account_file(key_path)
        client = bigquery.Client(credentials=credentials, project=credentials.project_id)
        
        query = f"""
            SELECT *
            FROM `{project_id}.{dataset_id}.{table_id}`
        """
        
        df = client.query(query).to_dataframe()
        return df
    except Exception as e:
        st.error(f"Error conectando a BigQuery: {e}")
        return pd.DataFrame() # Retorna vacío si falla

# Cargamos los datos
df = cargar_datos_bq()

# --- 3. INTERFAZ VISUAL (DASHBOARD) ---

st.title("🎧 Monitor de Precios: Auriculares Bluetooth")
st.markdown("### Datos extraídos en tiempo real desde Mercado Libre API -> BigQuery")

if not df.empty:
    # --- A. METRICAS (KPIs) ---
    col1, col2, col3 = st.columns(3)
    
    promedio = df['price'].mean()
    mas_barato = df['price'].min()
    total_stock = df['available_quantity'].sum()
    
    col1.metric("Precio Promedio", f"${promedio:,.0f}")
    col2.metric("Opción más barata", f"${mas_barato:,.0f}")
    col3.metric("Stock Total en Mercado", f"{total_stock} u.")
    
    st.divider()

    # --- B. GRÁFICOS ---
    c1, c2 = st.columns((2, 1)) # Columna izquierda más ancha
    
    with c1:
        st.subheader("Comparativa de Precios por Modelo")
        # Gráfico de Barras con Plotly
        fig_bar = px.bar(
            df.sort_values('price'), 
            x='price', 
            y='title',
            orientation='h',
            text='price',
            color='price',
            title="Ranking de Precios (Menor a Mayor)"
        )
        fig_bar.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with c2:
        st.subheader("Distribución de Stock")
        # Gráfico de Torta (Pie Chart)
        fig_pie = px.pie(
            df, 
            values='available_quantity', 
            names='title',
            title="Cuota de Stock por Producto"
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    # --- C. TABLA DE DATOS ---
    st.subheader("📦 Detalle de Datos (Raw Data)")
    st.dataframe(df)

else:
    st.warning("No se encontraron datos. Revisa la conexión o ejecuta el script ETL primero.")