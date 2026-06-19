"""
Migracion: dataset de taxis de NYC (Parquet, ~3M filas)  ->  Google BigQuery.


    1. EXTRAER   -> leer con pandas
    2. MAPEAR    -> traducir los tipos de pandas a tipos de BigQuery 
    3. CREAR     -> generar el esquema de la tabla en BigQuery
    4. CARGAR    -> subir los 3M de filas a la nube
    5. VALIDAR   -> confirmar que la cantidad de filas coincide
"""
import os
import time
import pandas as pd
from google.cloud import bigquery

# --- Configuración ---
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials/key.json"
PROJECT = "gen-lang-client-0705545239"
DATASET = "nyc_taxi"
TABLE = "yellow_trips_2024_01"
RUTA = "data/yellow_tripdata_2024-01.parquet"

# Diccionario de traducción: tipo de pandas -> tipo de BigQuery
PANDAS_TO_BQ = {
    "int64": "INTEGER",
    "int32": "INTEGER",
    "float64": "FLOAT",
    "float32": "FLOAT",
    "bool": "BOOLEAN",
    "object": "STRING",
    "str": "STRING",
    "datetime64[ns]": "TIMESTAMP",
    "datetime64[us]": "TIMESTAMP",
}


def map_pandas_dtype(dtype):
    """Traduce un dtype de pandas a un tipo de BigQuery. Default: STRING."""
    return PANDAS_TO_BQ.get(str(dtype), "STRING")


def construir_esquema(df):
    """Recorre las columnas y arma el esquema de BigQuery (lista de SchemaField)."""
    esquema = []
    for nombre, tipo in df.dtypes.items():
        bq_type = map_pandas_dtype(tipo)
        esquema.append(bigquery.SchemaField(nombre, bq_type))
    return esquema


def main():
    #1. EXTRAER 
    print("1. Leyendo el Parquet...")
    df = pd.read_parquet(RUTA)
    print(f"   {len(df):,} filas, {len(df.columns)} columnas.")

    # 2. MAPEAR tipos 
    print("\n2. Traduciendo tipos a BigQuery:")
    esquema = construir_esquema(df)
    for campo in esquema:
        print(f"   {campo.name:25} -> {campo.field_type}")

    # 3 y 4. CREAR + CARGAR 
    print("\n3-4. Creando la tabla y cargando los datos a BigQuery...")
    client = bigquery.Client(project=PROJECT)
    table_id = f"{PROJECT}.{DATASET}.{TABLE}"

    job_config = bigquery.LoadJobConfig(
        schema=esquema,
        # WRITE_TRUNCATE: si la tabla ya existe, la reemplaza 
        write_disposition="WRITE_TRUNCATE",
    )

    inicio = time.time()
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()
    print(f"   Carga completada en {time.time() - inicio:.1f} segundos.")

    #5. VALIDAR
    print("\n5. Validando la migración...")
    tabla = client.get_table(table_id)
    filas_origen = len(df)
    filas_destino = tabla.num_rows
    print(f"   Filas en el origen (Parquet): {filas_origen:,}")
    print(f"   Filas en el destino (BigQuery): {filas_destino:,}")
    if filas_origen == filas_destino:
        print("   COINCIDEN. Migración exitosa.")
    else:
        print("   NO coinciden. Revisar.")

    print(f"\nTabla disponible en BigQuery: {table_id}")


if __name__ == "__main__":
    main()
