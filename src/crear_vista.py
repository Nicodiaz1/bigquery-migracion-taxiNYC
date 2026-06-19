"""
Crea una VISTA 
"""
import os
from google.cloud import bigquery

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials/key.json"
PROJECT = "gen-lang-client-0705545239"
ORIGEN = f"{PROJECT}.nyc_taxi.yellow_trips_2024_01"
VISTA = f"{PROJECT}.nyc_taxi.trips_clean"

client = bigquery.Client(project=PROJECT)

sql = f"""
CREATE OR REPLACE VIEW `{VISTA}` AS
SELECT
    tpep_pickup_datetime,
    DATE(tpep_pickup_datetime)            AS dia,
    EXTRACT(HOUR FROM tpep_pickup_datetime) AS hora,
    payment_type,
    CASE payment_type
        WHEN 1 THEN 'Tarjeta'
        WHEN 2 THEN 'Efectivo'
        WHEN 3 THEN 'Sin cargo'
        WHEN 4 THEN 'Disputa'
        ELSE 'Sin dato'
    END AS forma_pago,
    passenger_count,
    trip_distance,
    CASE
        WHEN trip_distance < 2 THEN '1. Corto (<2 mi)'
        WHEN trip_distance < 5 THEN '2. Medio (2-5 mi)'
        ELSE '3. Largo (>5 mi)'
    END AS rango_distancia,
    fare_amount,
    tip_amount,
    total_amount
FROM `{ORIGEN}`
WHERE total_amount BETWEEN 0 AND 500     -- saca montos absurdos (errores)
  AND trip_distance BETWEEN 0 AND 100    -- saca distancias imposibles
"""

print("Creando la vista trips_clean...")
client.query(sql).result()
print(f" Vista creada: {VISTA}")

# Verificamos: cuntas filas quedaron tras limpiar
q = f"SELECT COUNT(*) AS n FROM `{VISTA}`"
n = list(client.query(q).result())[0].n
print(f"Filas limpias en la vista: {n:,}")
