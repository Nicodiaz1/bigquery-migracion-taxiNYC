# NYC Taxi → BigQuery Migration & Dashboard 

End-to-end **data pipeline** that migrates ~3 million NYC taxi trip records from a Parquet file into **Google BigQuery**, cleans and models the data into an analytics view, and visualizes it in an interactive **Looker Studio** dashboard.

Built as a realistic, production-style project: virtual environment, service-account authentication, secrets kept out of version control, automatic type mapping, and post-migration validation.

---

##  Live Dashboard

**[ View the interactive dashboard in Looker Studio](https://datastudio.google.com/reporting/93442792-b348-4529-8e4a-2d96d0ae9583)**

![Dashboard](screenshots/dashboard.png)

---

## What it does

| Stage | Description |
|-------|-------------|
| **Extract** | Reads a ~3M-row Parquet dataset with pandas |
| **Map types** | Translates pandas dtypes to BigQuery types (`INTEGER`, `FLOAT`, `TIMESTAMP`, `STRING`...) |
| **Create schema** | Builds the BigQuery table schema automatically from the data |
| **Load** | Uploads all 2.96M rows to BigQuery (~55s) |
| **Validate** | Compares source vs destination row counts to confirm integrity |
| **Model** | Creates a clean SQL view: filters outliers, adds derived columns (hour, day, distance bucket) |
| **Visualize** | Connects the view to a Looker Studio dashboard |

---

## Architecture

```
Parquet file (NYC TLC, ~3M rows)
          │  pandas
          ▼
  Type mapping  →  BigQuery schema
          │  google-cloud-bigquery
          ▼
  BigQuery table: yellow_trips_2024_01   (raw, 2.96M rows)
          │  SQL (CREATE VIEW)
          ▼
  BigQuery view: trips_clean   (cleaned, outliers removed, +derived columns)
          │
          ▼
  Looker Studio dashboard
```

---

## Dataset
[NYC Yellow Taxi Trip Records](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) — January 2024
- **2,964,624 rows**, 19 columns
- Mixed types: integers, floats, timestamps, strings
- ~140k missing values detected during exploration
- ~35k outliers (impossible amounts/distances) filtered out in the analytics view

---

## Key insights (from the migrated data)

- **Card payments dominate**: 2.3M trips paid by card, with a higher average ticket ($28) than cash ($23).
- **Tips scale with distance**: short trips average **$2.17** in tips vs **$7.83** for long trips (3.6× more).
- **Peak hours**: trip volume builds through the day and peaks around **6 PM**, with the lowest activity at 3–5 AM.
- **Total revenue** for the month: **$80.3M** across ~2.9M trips.

---

## Project structure
```
migracion/
├── data/                   # dataset (gitignored — download with the script)
├── credentials/            # service-account key (gitignored — never commit!)
├── screenshots/            # dashboard image for this README
├── src/
│   ├── descargar_datos.py    # downloads the dataset
│   ├── explorar.py           # explores the data before migrating
│   ├── test_conexion.py      # verifies the BigQuery connection
│   ├── migrar.py             # the migration pipeline (main)
│   ├── crear_vista.py        # creates the clean analytics view (SQL)
│   └── analizar.py           # analytical queries on the migrated data
├── requirements.txt
└── README.md
```

---

## How to run

```bash
# 1. Create the virtual environment and install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 2. Download the dataset
python src/descargar_datos.py

# 3. Add your Google Cloud service-account key at credentials/key.json
#    and set your PROJECT id in the scripts.

# 4. Test the connection
python src/test_conexion.py

# 5. Run the migration
python src/migrar.py

# 6. Create the clean analytics view
python src/crear_vista.py

# 7. Analyze the migrated data
python src/analizar.py
```

---

## Security note
The service-account key (`credentials/key.json`) and the dataset are **excluded from version control** via `.gitignore`. Credentials should never be committed to a repository.

---

## Tech stack
Python · pandas · pyarrow · Google BigQuery · SQL · Looker Studio · Google Cloud (service-account auth)

## Author
Nicolas Diaz — nicolasdiaaz0@gmail.com
