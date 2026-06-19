"""
Test de conexión a BigQuery.
Antes de migrar nada, confirmamos que podemos conectarnos y que el dataset existe.
"""
import os
from google.cloud import bigquery

# Le decimos a Google dónde está nuestra clave (la cuenta de servicio).
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials/key.json"

PROJECT = "gen-lang-client-0705545239"
DATASET = "nyc_taxi"

print("Conectando a BigQuery...")
client = bigquery.Client(project=PROJECT)
print(f"Conectado al proyecto: {client.project}")

# Listamos los datasets que existen en el proyecto.
print("\nDatasets en tu proyecto:")
for ds in client.list_datasets():
    print(" -", ds.dataset_id)

# Una mini-consulta para confirmar que podemos correr SQL.
print("\nCorriendo una consulta de prueba...")
resultado = client.query("SELECT 1 + 1 AS suma").result()
for fila in resultado:
    print("SELECT 1 + 1 =", fila.suma)

print("\n Conexión OK. Listos para migrar.")
