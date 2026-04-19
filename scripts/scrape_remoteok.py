import requests
import pandas as pd
import os

print("DEBUT SCRIPT REMOTE OK")

url = "https://remoteok.com/api"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status code:", response.status_code)

data = response.json()

jobs = []

for item in data:
    if not isinstance(item, dict):
        continue
    
    jobs.append({
        "job_title": item.get("position"),
        "company": item.get("company"),
        "location": item.get("location"),
        "url": item.get("url"),
        "skills": ", ".join(item.get("tags", [])) if item.get("tags") else None,
        "source": "remoteok"
    })

df = pd.DataFrame(jobs)

os.makedirs("data/raw", exist_ok=True)

df.to_csv("data/raw/remoteok_jobs.csv", index=False)

print("Nombre de jobs:", len(df))
print(df.head())
print("Fichier créé")