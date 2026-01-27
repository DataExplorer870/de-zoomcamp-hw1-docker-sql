import pandas as pd
from sqlalchemy import create_engine

# Connect to Postgres
engine = create_engine("postgresql://postgres:postgres@db:5432/ny_taxi")

# Load green taxi data
df = pd.read_parquet("green_tripdata_2025-11.parquet")
df.to_sql("green_tripdata", engine, if_exists="replace", index=False)

# Load taxi zones
zones = pd.read_csv("taxi_zone_lookup.csv")
zones.to_sql("taxi_zone_lookup", engine, if_exists="replace", index=False)
