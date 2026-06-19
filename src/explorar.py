"""
Exploración del dataset antes de migrar.

"""
import pandas as pd

RUTA = "data/yellow_tripdata_2024-01.parquet"

df = pd.read_parquet(RUTA)

print("\n=== TAMAÑO ===")
print(f"Filas:    {len(df):,}")
print(f"Columnas: {len(df.columns)}")

print("\n=== COLUMNAS Y TIPOS ===")
print(df.dtypes)

print("\n=== PRIMERAS 3 FILAS ===")
print(df.head(3).to_string())

print("\n=== NULOS POR COLUMNA ===")
print(df.isna().sum())
