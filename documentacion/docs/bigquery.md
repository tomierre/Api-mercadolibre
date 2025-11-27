---

#### Archivo 3: `docs/bigquery.md`

```markdown
# Fase 2: Carga en Google BigQuery

Para la persistencia de datos, se eligió **Google BigQuery** por su escalabilidad y capa gratuita.

## Configuración de Seguridad (IAM)
Se creó una **Service Account** con los siguientes roles mínimos necesarios:
* `BigQuery Data Owner`: Para crear y modificar tablas.
* `BigQuery Job User`: Para ejecutar trabajos de carga.

## Script de Carga

El siguiente snippet muestra cómo autenticamos y subimos el DataFrame usando `pandas-gbq`.

```python
from google.oauth2 import service_account
import pandas_gbq

# Ruta al archivo de claves (NO subir al repositorio)
KEY_PATH = "credenciales_gcp_seguras.json"
PROJECT_ID = "tu-proyecto-id-gcp"
TABLE_ID = "ecommerce_data.precios_monitor"

def cargar_bigquery(df):
    print(f"Subiendo {len(df)} registros a la nube...")
    
    credentials = service_account.Credentials.from_service_account_file(KEY_PATH)
    
    df.to_gbq(
        destination_table=TABLE_ID,
        project_id=PROJECT_ID,
        credentials=credentials,
        if_exists='replace' # 'append' para histórico
    )