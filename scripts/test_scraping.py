import requests

print("DEBUT DU SCRIPT")

url = "https://www.indeed.fr/jobs?q=data+engineer&l=France"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "fr-FR,fr;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive"
}

response = requests.get(url, headers=headers)

print("Status code:", response.status_code)
print("Longueur HTML:", len(response.text))
print(response.text[:500])