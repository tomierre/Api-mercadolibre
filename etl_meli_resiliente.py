import requests
import pandas as pd
import warnings
from google.oauth2 import service_account
import pandas_gbq

# Silenciar advertencias
warnings.filterwarnings("ignore")

# --- CONFIGURACIÓN ---
# 1. Tus credenciales de MELI (si las usas)
CLIENT_ID = "TU_CLIENT_ID_AQUI"
CLIENT_SECRET = "TU_CLIENT_SECRET_AQUI"

# 2. Tu archivo de Google Cloud (La llave que acabas de bajar)
KEY_PATH = "portfolio-data-479515-30c45df1a905.json"  # <--- ASEGÚRATE QUE ESTE NOMBRE SEA CORRECTO

# 3. Dónde guardar en BigQuery (Proyecto.Dataset.Tabla)
# Reemplaza 'tu-id-de-proyecto' con el ID real que sale en Google Cloud (no el nombre, el ID)
PROJECT_ID = "TU_PROYECTO_ID_AQUI" 
DATASET_ID = "TU_DATASET_AQUI"
TABLE_ID = "TU_TABLA_AQUI"

# --- DATOS DE RESPALDO (MOCK) ---
MOCK_DATA = [
    {"id": "MLA1", "title": "Auriculares F9-5 Tws", "price": 8500, "available_quantity": 100},
    {"id": "MLA2", "title": "Xiaomi Redmi Airdots 2", "price": 15000, "available_quantity": 50},
    {"id": "MLA3", "title": "Sony Wh-ch520", "price": 46000, "available_quantity": 12},
    {"id": "MLA4", "title": "Jbl Tune 510bt", "price": 52000, "available_quantity": 200},
    {"id": "MLA5", "title": "Moto Xt220", "price": 32000, "available_quantity": 5},
]

def extraer_datos():
    # ... (Aquí iría tu lógica de conexión a la API que vimos antes) ...
    # Para simplificar y probar la subida a BQ, usaremos el Mock directamente por ahora
    print("🛡️ Usando datos de respaldo para prueba de carga...")
    return pd.DataFrame(MOCK_DATA)

def cargar_a_bigquery(df):
    print(f"\n🚀 Iniciando carga a BigQuery: {PROJECT_ID}.{DATASET_ID}.{TABLE_ID}")
    
    try:
        # Autenticación con el archivo JSON
        credentials = service_account.Credentials.from_service_account_file(KEY_PATH)
        
        # Enviamos el DataFrame a BigQuery
        # if_exists='replace' -> Borra la tabla vieja y pone la nueva
        # if_exists='append' -> Agrega datos al final
        df.to_gbq(
            destination_table=f"{DATASET_ID}.{TABLE_ID}",
            project_id=PROJECT_ID,
            credentials=credentials,
            if_exists='replace' 
        )
        print("✅ ¡ÉXITO! Los datos ya están en la nube.")
        print("   -> Ve a tu consola de BigQuery para verlos.")
        
    except Exception as e:
        print(f"❌ Error al subir a BigQuery: {e}")

if __name__ == "__main__":
    # 1. Extract & Transform
    df = extraer_datos()
    
    # Agregamos una columna de fecha para saber cuándo corrió el script
    df['fecha_carga'] = pd.Timestamp.now()
    
    print("📊 Datos listos para subir:")
    print(df.head())
    
    # 2. Load (Carga)
    # IMPORTANTE: Reemplaza 'tu-id-de-proyecto-gcp' arriba antes de correrlo
    cargar_a_bigquery(df)