---

#### Archivo 4: `docs/dashboard.md`

```markdown
# Fase 3: Visualización con Streamlit

La interfaz de usuario fue construida en **Streamlit** para permitir interactividad completa usando Python puro.

## Características del Dashboard
* **KPIs en tiempo real:** Precio promedio y Stock total.
* **Gráficos interactivos:** Usando `plotly.express` para visualizar la distribución de precios.
* **Conexión directa:** Lee directamente de BigQuery sin intermediarios (CSV).

## Vista Previa del Código (`app.py`)

```python
import streamlit as st
import plotly.express as px
from google.cloud import bigquery

st.set_page_config(page_title="Monitor MELI", layout="wide")

@st.cache_data
def obtener_datos():
    # Consulta SQL optimizada
    query = "SELECT title, price, available_quantity FROM `tu-proyecto.dataset.tabla`"
    # ... ejecución de query ...
    return df

st.title("🎧 Monitor de Mercado")
# ... código de visualización ...