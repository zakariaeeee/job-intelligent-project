import pandas as pd
from sqlalchemy import create_engine

print("DEBUT LOAD POSTGRES")

# ⚠️ maintenant tu as mis le mot de passe = postgres
user = "postgres"
password = "postgres"
host = "localhost"
port = "5432"
database = "job_db"

# connexion
engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")

# lire ton fichier clean
df = pd.read_csv("data/processed/remoteok_jobs_clean.csv")

print("Nombre de lignes :", len(df))

# envoyer vers PostgreSQL
df.to_sql("jobs", engine, if_exists="replace", index=False)

print("Table jobs créée et données insérées")