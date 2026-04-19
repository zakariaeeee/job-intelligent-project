import pandas as pd
import os

print("DEBUT NETTOYAGE REMOTE OK")

input_file = "data/raw/remoteok_jobs.csv"
output_file = "data/processed/remoteok_jobs_clean.csv"

df = pd.read_csv(input_file)

print("Nombre de lignes avant nettoyage :", len(df))

# supprimer les lignes sans titre de poste
df = df[df["job_title"].notna()]

# supprimer doublons
df = df.drop_duplicates(subset=["job_title", "company", "url"])

# nettoyer les colonnes texte
text_columns = ["job_title", "company", "location", "url", "skills", "source"]

for col in text_columns:
    if col in df.columns:
        df[col] = df[col].fillna("").astype(str).str.strip()

# créer le dossier de sortie si besoin
os.makedirs("data/processed", exist_ok=True)

# sauvegarde
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("Nombre de lignes après nettoyage :", len(df))
print(df.head())
print("Fichier clean créé :", output_file)