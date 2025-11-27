---

#### Archivo 2: `docs/extraccion.md`

```markdown
# Fase 1: Extracción y Transformación (ETL)

El script principal se encarga de conectar con la API de Mercado Libre. Debido a las protecciones WAF de la plataforma, se implementó una estrategia de **"Resiliencia con Fallback"**.

## Estrategia de Conexión
1.  Intento de conexión directa vía API oficial (OAuth).
2.  Si falla (Error 403), intento de scraping ético con `cloudscraper`.
3.  Si falla, activación de **Mock Data** para garantizar la continuidad del pipeline.

## Código del ETL (`etl_pipeline.py`)

```python
import requests
import pandas as pd
import cloudscraper

# --- CONFIGURACIÓN ---
# NOTA: Las credenciales deben cargarse desde variables de entorno en producción
CLIENT_ID = "TU_CLIENT_ID" 
CLIENT_SECRET = "TU_CLIENT_SECRET"

def extraer_datos(query="auriculares"):
    """
    Función híbrida que intenta obtener datos de la API 
    y utiliza datos simulados en caso de bloqueo.
    """
    url = f"[https://api.mercadolibre.com/sites/MLA/search?q=](https://api.mercadolibre.com/sites/MLA/search?q=){query}"
    
    # ... Lógica de extracción ...
    
    # Transformación con Pandas
    df['fecha_carga'] = pd.Timestamp.now()
    df['descuento_detectado'] = df['original_price'] < df['price']
    
    return df