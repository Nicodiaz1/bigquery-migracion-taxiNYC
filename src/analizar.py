"""
Análisis sobre los datos YA migrados a BigQuery.
Cierra el círculo: migramos -> ahora consultamos en la nube para sacar insights.
"""
import os
import warnings
from google.cloud import bigquery

warnings.filterwarnings("ignore") 
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials/key.json"
PROJECT = "gen-lang-client-0705545239"
TABLA = f"{PROJECT}.nyc_taxi.yellow_trips_2024_01"

client = bigquery.Client(project=PROJECT)

print("=== Viajes y ticket promedio por tipo de pago ===")
q1 = f"""
    SELECT
        payment_type,
        COUNT(*) AS viajes,
        ROUND(AVG(total_amount), 2) AS ticket_promedio
    FROM `{TABLA}`
    GROUP BY payment_type
    ORDER BY viajes DESC
"""
print(client.query(q1).result().to_dataframe().to_string(index=False))

print("\n=== Top 5 días con más viajes ===")
q2 = f"""
    SELECT
        DATE(tpep_pickup_datetime) AS dia,
        COUNT(*) AS viajes
    FROM `{TABLA}`
    GROUP BY dia
    ORDER BY viajes DESC
    LIMIT 5
"""
print(client.query(q2).result().to_dataframe().to_string(index=False))

print("\n=== Propina promedio según distancia del viaje ===")
q3 = f"""
    SELECT
        CASE
            WHEN trip_distance < 2 THEN '1. corto (<2 mi)'
            WHEN trip_distance < 5 THEN '2. medio (2-5 mi)'
            ELSE '3. largo (>5 mi)'
        END AS tipo_viaje,
        COUNT(*) AS viajes,
        ROUND(AVG(tip_amount), 2) AS propina_promedio
    FROM `{TABLA}`
    WHERE trip_distance > 0
    GROUP BY tipo_viaje
    ORDER BY tipo_viaje
"""
print(client.query(q3).result().to_dataframe().to_string(index=False))
