"""
Descarga el dataset de taxis de NYC 
"""
import urllib.request
from pathlib import Path

URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet"
DESTINO = Path("data/yellow_tripdata_2024-01.parquet")

DESTINO.parent.mkdir(exist_ok=True)
if DESTINO.exists():
    print(f"Ya existe: {DESTINO}")
else:
    print(f"Descargando {URL} ...")
    urllib.request.urlretrieve(URL, DESTINO)
    print(f"Listo: {DESTINO} ({DESTINO.stat().st_size / 1e6:.0f} MB)")
