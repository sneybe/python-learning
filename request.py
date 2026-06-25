import requests

# Appeler notre API Iris !
url = "http://192.168.65.44:5001/predict"

data = {
    "inputs": [[5.1, 3.5, 1.4, 0.2]]
}

response = requests.post(url, json=data)

print(f"Status : {response.status_code}")
print(f"Réponse : {response.json()}")